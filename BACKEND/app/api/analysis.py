"""Analysis and Chat API routes — RAG Q&A and document summaries."""

import asyncio
from datetime import datetime, timezone

from fastapi import APIRouter, Depends, HTTPException, Request

from app.core.dependencies import get_current_user
from app.core.limiter import limiter
from app.models.document import LegalDocument
from app.models.session import ChatSession
from app.models.user import User
from app.models.verification import ResponseVerification
from app.schemas.schemas import (
    AnalysisSummaryResponse,
    ChatRequest,
    ChatResponse,
    Citation,
    TranslationDetail,
)
from app.services.rag import rag_query
from app.services.translator import detect_language, translate_response_to_languages

router = APIRouter(prefix="/api/analysis", tags=["Analysis"])


@router.post("/chat", response_model=ChatResponse)
@limiter.limit("30/minute")
async def chat_with_documents(request: Request, req: ChatRequest, user: User = Depends(get_current_user)):
    """
    Ask a natural-language question about uploaded documents.
    Uses RAG pipeline: embed query → retrieve chunks → LLM generation.
    
    Supports:
    - Multi-language queries and responses
    - Human verification of responses
    - Language detection and translation
    """
    # Validate all doc_ids belong to user (parallel fetch)
    doc_name_map = {}
    docs = await asyncio.gather(*(LegalDocument.get(doc_id) for doc_id in req.doc_ids))
    for doc_id, doc in zip(req.doc_ids, docs):
        if not doc or doc.user_id != str(user.id):
            raise HTTPException(status_code=404, detail=f"Document {doc_id} not found")
        if doc.status != "ready":
            raise HTTPException(
                status_code=400,
                detail=f"Document '{doc.original_name}' is still processing. Please wait.",
            )
        doc_name_map[doc_id] = doc.original_name

    # Detect query language if not specified
    query_language = req.query_language or "en"
    if query_language == "en":  # Auto-detect if English specified
        detected = await detect_language(req.query)
        query_language = detected.get("language", "en")

    # Get or create chat session
    session = None
    chat_history = []
    if req.session_id:
        session = await ChatSession.get(req.session_id)
        if session and session.user_id == str(user.id):
            chat_history = session.messages
        else:
            session = None

    if not session:
        session = ChatSession(
            user_id=str(user.id),
            doc_ids=req.doc_ids,
            title=req.query[:80],
        )
        await session.insert()

    # Add user message to history
    session.messages.append({
        "role": "user",
        "content": req.query,
        "language": query_language,
        "timestamp": datetime.now(timezone.utc).isoformat(),
    })

    # Run RAG pipeline
    result = await rag_query(
        user_id=str(user.id),
        query=req.query,
        doc_ids=req.doc_ids,
        doc_name_map=doc_name_map,
        chat_history=chat_history,
        search_method=req.search_method,
        keyword_weight=req.keyword_weight,
        lambda_param=req.lambda_param,
    )

    answer_text = result["answer"]
    
    # Handle language translation if requested
    translations = None
    if req.response_languages and len(req.response_languages) > 0:
        try:
            translation_result = await translate_response_to_languages(
                response_text=answer_text,
                target_languages=req.response_languages,
                source_language="en"
            )
            
            translations = {
                lang: TranslationDetail(
                    language=trans.get("language", "Unknown"),
                    language_code=lang,
                    text=trans.get("text", answer_text),
                    error=trans.get("error")
                )
                for lang, trans in translation_result.get("translations", {}).items()
            }
        except Exception as e:
            print(f"[CHAT] Translation error: {e}")
            # Don't fail the chat if translation fails

    # Create verification record if requested
    verification_id = None
    verification_status = None
    if req.require_human_verification:
        verification = ResponseVerification(
            user_id=str(user.id),
            chat_session_id=str(session.id),
            llm_response=answer_text,
            llm_response_tokens=len(answer_text.split()),
            query=req.query,
            doc_ids=req.doc_ids,
            citations=[
                {
                    "doc_name": c["doc_name"],
                    "page_number": c.get("page_number"),
                    "clause_text": c["clause_text"],
                    "clause_type": c.get("clause_type"),
                }
                for c in result["citations"]
            ],
            search_method=req.search_method,
        )
        await verification.insert()
        verification_id = str(verification.id)
        verification_status = "pending"

    # Add assistant message to history
    session.messages.append({
        "role": "assistant",
        "content": answer_text,
        "citations": result["citations"],
        "verification_id": verification_id,
        "timestamp": datetime.now(timezone.utc).isoformat(),
    })
    session.updated_at = datetime.now(timezone.utc)
    await session.save()

    # Build response citations
    citations = [
        Citation(
            doc_name=c["doc_name"],
            page_number=c.get("page_number"),
            clause_text=c["clause_text"],
            clause_type=c.get("clause_type"),
        )
        for c in result["citations"]
    ]

    return ChatResponse(
        answer=answer_text,
        citations=citations,
        session_id=str(session.id),
        translations=translations,
        detected_language=query_language,
        verification_id=verification_id,
        requires_verification=req.require_human_verification,
        verification_status=verification_status,
    )


@router.get("/{doc_id}/summary", response_model=AnalysisSummaryResponse)
@limiter.limit("30/minute")
async def get_analysis_summary(request: Request, doc_id: str, user: User = Depends(get_current_user)):
    """Get clause extraction and risk analysis summary for a document."""
    doc = await LegalDocument.get(doc_id)
    if not doc or doc.user_id != str(user.id):
        raise HTTPException(status_code=404, detail="Document not found")

    if doc.status != "ready":
        raise HTTPException(status_code=400, detail="Document is still processing")

    return AnalysisSummaryResponse(
        doc_id=str(doc.id),
        doc_name=doc.original_name,
        page_count=doc.page_count,
        clauses=doc.clauses,
        risk_score=doc.risk_score or 0,
        risk_level=doc.risk_level or "Unknown",
        risk_flags=doc.risk_flags,
    )


@router.get("/sessions", response_model=list)
async def list_chat_sessions(user: User = Depends(get_current_user)):
    """List all chat sessions for the current user."""
    sessions = await ChatSession.find(
        ChatSession.user_id == str(user.id)
    ).sort("-updated_at").to_list()

    return [
        {
            "id": str(s.id),
            "title": s.title,
            "doc_ids": s.doc_ids,
            "message_count": len(s.messages),
            "created_at": s.created_at.isoformat(),
            "updated_at": s.updated_at.isoformat(),
        }
        for s in sessions
    ]


@router.get("/sessions/{session_id}")
async def get_chat_session(session_id: str, user: User = Depends(get_current_user)):
    """Get full chat history for a session."""
    session = await ChatSession.get(session_id)
    if not session or session.user_id != str(user.id):
        raise HTTPException(status_code=404, detail="Session not found")

    return {
        "id": str(session.id),
        "title": session.title,
        "doc_ids": session.doc_ids,
        "messages": session.messages,
        "created_at": session.created_at.isoformat(),
        "updated_at": session.updated_at.isoformat(),
    }
