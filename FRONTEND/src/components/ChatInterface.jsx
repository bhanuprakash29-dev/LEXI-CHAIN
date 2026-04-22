import { useState, useRef, useEffect } from 'react';
import { useChat } from '../context/ChatContext';
import { HiOutlinePaperAirplane } from 'react-icons/hi';
import ReactMarkdown from 'react-markdown';
import remarkGfm from 'remark-gfm';

export default function ChatInterface({ docIds }) {
  const { messages, isTyping, sendMessage } = useChat();
  const [input, setInput] = useState('');
  const messagesEndRef = useRef(null);

  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, [messages, isTyping]);

  const handleSend = async () => {
    const query = input.trim();
    if (!query || !docIds?.length) return;
    setInput('');
    try { await sendMessage(query, docIds); } catch {}
  };

  const handleKeyDown = (e) => {
    if (e.key === 'Enter' && !e.shiftKey) { e.preventDefault(); handleSend(); }
  };

  return (
    <div className="flex flex-col h-full">
      {/* Messages */}
      <div className="flex-1 overflow-y-auto p-5 space-y-4">
        {messages.length === 0 && (
          <div className="text-center mt-20 animate-fade-in">
            <div className="w-12 h-12 mx-auto rounded-2xl bg-[#f5f5f7] flex items-center justify-center mb-3">
              <span className="text-xl">💬</span>
            </div>
            <p className="text-sm font-semibold text-[#1d1d1f]">Ask anything about your documents</p>
            <p className="text-xs text-[#86868b] mt-1 max-w-xs mx-auto">
              e.g., "Does this contract auto-renew?" or "Summarize the termination clause"
            </p>
          </div>
        )}

        {messages.map((msg, i) => (
          <div key={i} className={`flex ${msg.role === 'user' ? 'justify-end' : 'justify-start'} animate-slide-up`}>
            <div className={`max-w-[80%] rounded-[18px] px-4 py-3 ${
              msg.role === 'user'
                ? 'bg-[#0071e3] text-white rounded-br-md'
                : 'bg-[#f5f5f7] text-[#1d1d1f] rounded-bl-md'
            }`}>
              {msg.role === 'user' ? (
                <p className="whitespace-pre-wrap text-sm">{msg.content}</p>
              ) : (
                <div className="prose prose-sm max-w-none prose-headings:text-[#1d1d1f] prose-p:text-[#1d1d1f] prose-strong:text-[#1d1d1f] prose-code:bg-white/60 prose-code:px-1.5 prose-code:py-0.5 prose-code:rounded-md prose-code:text-xs prose-pre:bg-white prose-pre:border prose-pre:border-[#e8e8ed] prose-pre:rounded-apple prose-a:text-[#0071e3] prose-li:text-[#1d1d1f] prose-table:text-sm">
                  <ReactMarkdown remarkPlugins={[remarkGfm]}>{msg.content}</ReactMarkdown>
                </div>
              )}

              {msg.citations?.length > 0 && (
                <div className="mt-3 space-y-1.5">
                  <p className="text-[10px] font-semibold text-[#86868b] uppercase tracking-widest">Sources</p>
                  {msg.citations.map((cite, j) => (
                    <div key={j} className="bg-white/60 backdrop-blur rounded-apple p-2 text-xs">
                      <div className="flex items-center justify-between mb-0.5">
                        <span className="font-medium text-[#0071e3]">{cite.doc_name}</span>
                        {cite.page_number && <span className="text-[#86868b]">p.{cite.page_number}</span>}
                      </div>
                      <p className="text-[#6e6e73] line-clamp-2">{cite.clause_text}</p>
                    </div>
                  ))}
                </div>
              )}
            </div>
          </div>
        ))}

        {isTyping && (
          <div className="flex justify-start animate-fade-in">
            <div className="bg-[#f5f5f7] rounded-[18px] rounded-bl-md px-4 py-3">
              <div className="flex gap-1">
                <div className="w-1.5 h-1.5 bg-[#86868b] rounded-full animate-bounce" style={{ animationDelay: '0ms' }} />
                <div className="w-1.5 h-1.5 bg-[#86868b] rounded-full animate-bounce" style={{ animationDelay: '150ms' }} />
                <div className="w-1.5 h-1.5 bg-[#86868b] rounded-full animate-bounce" style={{ animationDelay: '300ms' }} />
              </div>
            </div>
          </div>
        )}
        <div ref={messagesEndRef} />
      </div>

      {/* Input */}
      <div className="border-t border-[#e8e8ed] p-3 bg-white/80 backdrop-blur-xl">
        <div className="flex items-end gap-2">
          <textarea
            value={input}
            onChange={(e) => setInput(e.target.value)}
            onKeyDown={handleKeyDown}
            placeholder={docIds?.length ? 'Ask about your documents...' : 'Select documents first...'}
            disabled={!docIds?.length || isTyping}
            rows={1}
            className="flex-1 resize-none min-h-[40px] max-h-[100px] px-4 py-2.5 bg-[#f5f5f7] rounded-full text-sm text-[#1d1d1f] placeholder:text-[#86868b] outline-none focus:ring-2 focus:ring-[#0071e3]/20 transition-all"
          />
          <button
            onClick={handleSend}
            disabled={!input.trim() || !docIds?.length || isTyping}
            className="w-9 h-9 rounded-full bg-[#0071e3] hover:bg-[#0077ED] flex items-center justify-center transition-all disabled:opacity-30 active:scale-95 shrink-0"
          >
            <HiOutlinePaperAirplane className="w-4 h-4 text-white rotate-90" />
          </button>
        </div>
      </div>
    </div>
  );
}
