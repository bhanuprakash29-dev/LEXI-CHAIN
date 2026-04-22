# API Quick Reference - Updated with Verification & Language

## Base URL
```
http://localhost:8000
```

## Authentication
All endpoints (except `/auth/*`) require Bearer token:
```
Authorization: Bearer {access_token}
```

---

## ✅ Authentication Endpoints

### Register User
```
POST /api/auth/register
{
    "email": "user@example.com",
    "password": "secure_password",
    "full_name": "John Doe"
}
```

### Login
```
POST /api/auth/login
{
    "email": "user@example.com",
    "password": "secure_password"
}

Returns: {"access_token": "...", "token_type": "bearer"}
```

---

## 📄 Document Endpoints

### Upload Document
```
POST /api/documents/upload
Content-Type: multipart/form-data

Form Data:
- file: <PDF/DOCX/TXT file>

Response:
{
    "id": "doc_id",
    "original_name": "contract.pdf",
    "status": "processing",
    "created_at": "2024-01-15T10:00:00Z"
}
```

### Get Document
```
GET /api/documents/{doc_id}

Response:
{
    "id": "doc_id",
    "original_name": "contract.pdf",
    "status": "ready",
    "page_count": 12,
    "risk_score": 7.2,
    "risk_level": "High",
    "clauses": [...],
    "created_at": "2024-01-15T10:00:00Z"
}
```

### List User Documents
```
GET /api/documents?status=ready&skip=0&limit=10

Response:
{
    "documents": [...],
    "total": 42
}
```

### Delete Document
```
DELETE /api/documents/{doc_id}
```

---

## 💬 Chat & Analysis Endpoints

### Chat with Documents (NEW: WITH VERIFICATION & LANGUAGE)
```
POST /api/analysis/chat

{
    "query": "What are the key risks?",
    "doc_ids": ["doc1", "doc2"],
    "session_id": "optional_session_id",
    
    "search_method": "hybrid",           # semantic|keyword|mmr|hybrid
    "keyword_weight": 0.3,               # 0-1
    "lambda_param": 0.6,                 # 0-1 (MMR diversity)
    
    "query_language": "hi",              # NEW: en|hi|te|ta|ka|ml|mr|gu|bn|pa
    "response_languages": ["hi", "en"],  # NEW: List of desired languages
    "require_human_verification": true   # NEW: Flag for verification
}

Response:
{
    "answer": "The key risks include...",
    "citations": [
        {
            "doc_name": "contract.pdf",
            "page_number": 3,
            "clause_text": "Clause text...",
            "clause_type": "risk"
        }
    ],
    "session_id": "session_id",
    
    "detected_language": "hi",                              # NEW
    "translations": {                                       # NEW
        "hi": {
            "language": "Hindi",
            "language_code": "hi",
            "text": "मुख्य जोखिमें...",
            "error": null
        },
        "en": {
            "language": "English",
            "language_code": "en",
            "text": "The key risks...",
            "error": null
        }
    },
    "verification_id": "verification_id",                   # NEW
    "requires_verification": true,                          # NEW
    "verification_status": "pending"                        # NEW
}
```

### Get Analysis Summary
```
GET /api/analysis/{doc_id}/summary

Response:
{
    "doc_id": "doc_id",
    "doc_name": "contract.pdf",
    "page_count": 12,
    "clauses": [...],
    "risk_score": 7.2,
    "risk_level": "High",
    "risk_flags": [...]
}
```

### List Chat Sessions
```
GET /api/analysis/sessions

Response:
[
    {
        "id": "session_id",
        "title": "Q&A about contract terms",
        "doc_ids": ["doc1"],
        "message_count": 5,
        "created_at": "2024-01-15T10:00:00Z",
        "updated_at": "2024-01-15T10:30:00Z"
    }
]
```

---

## ✅ Human Verification Endpoints (NEW)

### Get Pending Verifications
```
GET /api/verification/pending/{user_id}

Response:
{
    "count": 2,
    "verifications": [
        {
            "id": "verification_id",
            "query": "What are the risks?",
            "llm_response": "The risks include...",
            "created_at": "2024-01-15T10:30:00Z",
            "search_method": "hybrid"
        }
    ]
}
```

### Get Verification Details
```
GET /api/verification/{verification_id}

Response:
{
    "id": "verification_id",
    "query": "What are the risks?",
    "llm_response": "The risks include...",
    "citations": [...],
    "status": "pending",
    "confidence_score": 0.87,
    "created_at": "2024-01-15T10:30:00Z"
}
```

### Submit Verification (Approve/Reject/Modify)
```
POST /api/verification/{verification_id}/submit

{
    "verification_id": "verification_id",
    "action": "approve|reject|modify",
    "verified_response": "Modified text (required if action=modify)",
    "satisfaction_rating": 5,              # 1-5 scale
    "verification_notes": "Optional notes"
}

Response:
{
    "verification_id": "verification_id",
    "status": "approved|rejected|modified",
    "original_response": "Original text...",
    "verified_response": "Final text...",
    "satisfaction_rating": 5,
    "updated_at": "2024-01-15T10:35:00Z"
}
```

### Get Verification History
```
GET /api/verification/history/{user_id}

Response:
{
    "total": 42,
    "status_counts": {
        "pending": 2,
        "approved": 35,
        "rejected": 3,
        "modified": 2
    },
    "average_satisfaction": 4.6,
    "recent": [
        {
            "id": "verification_id",
            "query": "What are the terms?",
            "status": "approved",
            "satisfaction": 5,
            "verified_at": "2024-01-15T10:35:00Z"
        }
    ]
}
```

---

## 🌐 Language Translation Endpoints (NEW)

### Get Available Languages
```
GET /api/language/available

Response:
{
    "all_languages": [
        {"code": "en", "name": "English"},
        {"code": "hi", "name": "Hindi"},
        {"code": "te", "name": "Telugu"},
        {"code": "ta", "name": "Tamil"},
        {"code": "ka", "name": "Kannada"},
        {"code": "ml", "name": "Malayalam"},
        {"code": "mr", "name": "Marathi"},
        {"code": "gu", "name": "Gujarati"},
        {"code": "bn", "name": "Bengali"},
        {"code": "pa", "name": "Punjabi"}
    ],
    "indian_languages": [
        {"code": "hi", "name": "Hindi"},
        {"code": "te", "name": "Telugu"},
        ...
    ]
}
```

### Detect Language
```
POST /api/language/detect

Query Params:
- text: "समाप्ति खंड क्या हैं?"

Response:
{
    "language": "hi",
    "language_name": "Hindi",
    "confidence": 0.98,
    "script": "Devanagari"
}
```

### Translate Single Text
```
POST /api/language/translate

Query Params:
- text: "What are the termination clauses?"
- target_language: "hi"
- source_language: "en" (optional, defaults to "en")

Response:
{
    "original_text": "What are the termination clauses?",
    "translated_text": "समाप्ति खंड क्या हैं?",
    "source_language": "en",
    "target_language": "hi",
    "confidence": 0.92
}
```

### Translate to Multiple Languages
```
POST /api/language/translate-multi

Query Params:
- text: "The contract has key terms..."
- target_languages: ["hi", "te", "ta"]
- source_language: "en" (optional)

Response:
{
    "original_language": "en",
    "original_text": "The contract has key terms...",
    "target_languages": ["hi", "te", "ta"],
    "translations": {
        "hi": {
            "language": "Hindi",
            "text": "अनुबंध में मुख्य शर्तें हैं...",
            "error": null
        },
        "te": {
            "language": "Telugu",
            "text": "ఒప్పందంలో ప్రధాన నిబంధనలు ఉన్నాయి...",
            "error": null
        }
    }
}
```

---

## 🔄 Document Comparison Endpoints

### Compare Documents
```
POST /api/comparison

{
    "doc_ids": ["doc1", "doc2"],
    "aspects": ["termination", "renewal", "confidentiality"]
}

Response:
{
    "results": [
        {
            "aspect": "termination",
            "doc_results": [
                {
                    "doc_id": "doc1",
                    "doc_name": "contract1.pdf",
                    "finding": "Termination on 30 days notice",
                    "page": 5,
                    "clause_text": "..."
                }
            ],
            "summary": "Doc1 requires 30 days notice, Doc2 requires 60 days"
        }
    ]
}
```

---

## 👨‍💼 Admin Endpoints

### Get Platform Statistics
```
GET /api/admin/stats

Response:
{
    "total_users": 145,
    "total_documents": 523,
    "documents_processing": 12,
    "documents_ready": 489,
    "documents_error": 22,
    "avg_risk_score": 6.3,
    "high_risk_count": 87
}
```

### List All Users
```
GET /api/admin/users?skip=0&limit=20

Response:
{
    "users": [
        {
            "id": "user_id",
            "email": "user@example.com",
            "full_name": "John Doe",
            "is_active": true,
            "role": "user",
            "created_at": "2024-01-01T00:00:00Z"
        }
    ],
    "total": 145
}
```

### Update User
```
PATCH /api/admin/users/{user_id}

{
    "is_active": true,
    "role": "admin"
}
```

### Deactivate User
```
DELETE /api/admin/users/{user_id}
```

---

## 🔒 Rate Limiting

All endpoints have rate limits:
- `/api/analysis/chat`: 30 requests/minute
- `/api/documents/upload`: 10 requests/minute
- `/api/language/*`: 30 requests/minute
- `/api/verification/*`: 30 requests/minute
- Other endpoints: 60 requests/minute

**Rate Limit Headers**:
```
X-RateLimit-Limit: 30
X-RateLimit-Remaining: 28
X-RateLimit-Reset: 1705326600
```

---

## ❌ Error Responses

### 400 Bad Request
```json
{
    "detail": "Document is still processing. Please wait."
}
```

### 401 Unauthorized
```json
{
    "detail": "Not authenticated"
}
```

### 403 Forbidden
```json
{
    "detail": "Unauthorized"
}
```

### 404 Not Found
```json
{
    "detail": "Document not found"
}
```

### 429 Too Many Requests
```json
{
    "detail": "Rate limit exceeded"
}
```

### 500 Internal Server Error
```json
{
    "detail": "Internal server error"
}
```

---

## 📊 Request/Response Examples

### Complete Chat Flow with Verification & Translation
```bash
# 1. Chat with Hindi query, request verification and translations
curl -X POST "http://localhost:8000/api/analysis/chat" \
  -H "Authorization: Bearer {token}" \
  -H "Content-Type: application/json" \
  -d '{
    "query": "अनुबंध की मुख्य शर्तें क्या हैं?",
    "doc_ids": ["doc1"],
    "query_language": "hi",
    "response_languages": ["hi", "te", "en"],
    "require_human_verification": true,
    "search_method": "hybrid"
  }'

# 2. Get verification details
curl -X GET "http://localhost:8000/api/verification/{verification_id}" \
  -H "Authorization: Bearer {token}"

# 3. Submit verification (approve)
curl -X POST "http://localhost:8000/api/verification/{verification_id}/submit" \
  -H "Authorization: Bearer {token}" \
  -H "Content-Type: application/json" \
  -d '{
    "verification_id": "{verification_id}",
    "action": "approve",
    "satisfaction_rating": 5
  }'

# 4. Get verification history
curl -X GET "http://localhost:8000/api/verification/history/{user_id}" \
  -H "Authorization: Bearer {token}"
```

---

## 🚀 Quick Implementation Checklist

- [x] Core authentication & document management
- [x] RAG pipeline with hybrid search
- [x] Professional prompt engineering
- [x] Context window management
- [x] Human verification endpoints
- [x] Language translation endpoints
- [x] Chat integration with both features
- [ ] Frontend components for verification UI
- [ ] Frontend components for language UI
- [ ] End-to-end testing
- [ ] Production deployment

---

## 📞 Support

For API issues:
1. Check error message and status code
2. Verify authentication token is valid
3. Check rate limiting
4. Review request format against examples
5. Check server logs for details
