# Frontend Implementation Guide - Verification & Language Support

## Overview
This guide provides complete React component templates for implementing human verification and language translation features in the LEXI-CHAIN frontend.

---

## Part 1: Language Support Components

### 1. LanguageSelector Component

**File**: `FRONTEND/src/components/LanguageSelector.jsx`

```jsx
import React, { useState, useEffect } from 'react';
import { Globe, ChevronDown } from 'lucide-react';

const LanguageSelector = ({ 
  selectedLanguages = [], 
  onLanguageChange,
  disabled = false,
  variant = 'query' // 'query' or 'response'
}) => {
  const [isOpen, setIsOpen] = useState(false);
  const [languages, setLanguages] = useState([]);
  const [loading, setLoading] = useState(true);

  // Language list
  const availableLanguages = [
    { code: 'en', name: 'English', flag: '🇬🇧' },
    { code: 'hi', name: 'हिंदी (Hindi)', flag: '🇮🇳' },
    { code: 'te', name: 'తెలుగు (Telugu)', flag: '🇮🇳' },
    { code: 'ta', name: 'தமிழ் (Tamil)', flag: '🇮🇳' },
    { code: 'ka', name: 'ಕನ್ನಡ (Kannada)', flag: '🇮🇳' },
    { code: 'ml', name: 'മലയാളം (Malayalam)', flag: '🇮🇳' },
    { code: 'mr', name: 'मराठी (Marathi)', flag: '🇮🇳' },
    { code: 'gu', name: 'ગુજરાતી (Gujarati)', flag: '🇮🇳' },
    { code: 'bn', name: 'বাংলা (Bengali)', flag: '🇧🇩' },
    { code: 'pa', name: 'ਪੰਜਾਬੀ (Punjabi)', flag: '🇮🇳' },
  ];

  useEffect(() => {
    setLanguages(availableLanguages);
    setLoading(false);
  }, []);

  const handleLanguageToggle = (langCode) => {
    let newSelection;
    
    if (variant === 'query') {
      // Query: only one language at a time
      newSelection = [langCode];
    } else {
      // Response: multiple languages allowed
      if (selectedLanguages.includes(langCode)) {
        newSelection = selectedLanguages.filter(l => l !== langCode);
      } else {
        newSelection = [...selectedLanguages, langCode];
      }
    }
    
    onLanguageChange(newSelection);
  };

  const getSelectedLabel = () => {
    if (selectedLanguages.length === 0) return 'Select language';
    if (selectedLanguages.length === 1) {
      const lang = languages.find(l => l.code === selectedLanguages[0]);
      return lang?.name || 'Unknown';
    }
    return `${selectedLanguages.length} languages selected`;
  };

  return (
    <div className="relative inline-block w-full max-w-xs">
      {/* Button */}
      <button
        onClick={() => !disabled && setIsOpen(!isOpen)}
        disabled={disabled}
        className="w-full px-4 py-2 bg-white border border-gray-300 rounded-lg
                   flex items-center justify-between hover:border-blue-400
                   focus:outline-none focus:ring-2 focus:ring-blue-500
                   disabled:bg-gray-100 disabled:cursor-not-allowed
                   transition-colors duration-200"
      >
        <div className="flex items-center gap-2">
          <Globe size={18} className="text-gray-600" />
          <span className="text-sm font-medium text-gray-700">
            {getSelectedLabel()}
          </span>
        </div>
        <ChevronDown 
          size={18} 
          className={`text-gray-600 transition-transform ${isOpen ? 'rotate-180' : ''}`}
        />
      </button>

      {/* Dropdown */}
      {isOpen && (
        <div className="absolute z-50 w-full mt-2 bg-white border border-gray-300 
                        rounded-lg shadow-lg">
          <div className="max-h-64 overflow-y-auto p-2">
            {languages.map((language) => (
              <button
                key={language.code}
                onClick={() => handleLanguageToggle(language.code)}
                className={`w-full text-left px-3 py-2 rounded-md flex items-center 
                           justify-between hover:bg-blue-50 transition-colors
                           ${selectedLanguages.includes(language.code) 
                             ? 'bg-blue-100 text-blue-900' 
                             : 'text-gray-700'}`}
              >
                <div className="flex items-center gap-2">
                  <span className="text-lg">{language.flag}</span>
                  <span className="text-sm font-medium">{language.name}</span>
                </div>
                {selectedLanguages.includes(language.code) && (
                  <span className="text-blue-600">✓</span>
                )}
              </button>
            ))}
          </div>
        </div>
      )}

      {/* Close on outside click */}
      {isOpen && (
        <div 
          className="fixed inset-0 z-40" 
          onClick={() => setIsOpen(false)}
        />
      )}
    </div>
  );
};

export default LanguageSelector;
```

### 2. TranslationDisplay Component

**File**: `FRONTEND/src/components/TranslationDisplay.jsx`

```jsx
import React, { useState } from 'react';
import { Globe, Copy, Check } from 'lucide-react';

const TranslationDisplay = ({ 
  originalText, 
  translations = {},
  selectedLanguage = 'en',
  onLanguageChange 
}) => {
  const [copiedLanguage, setCopiedLanguage] = useState(null);

  const handleCopy = (language) => {
    const text = language === 'en' ? originalText : translations[language]?.text;
    if (text) {
      navigator.clipboard.writeText(text);
      setCopiedLanguage(language);
      setTimeout(() => setCopiedLanguage(null), 2000);
    }
  };

  const getDisplayText = () => {
    if (selectedLanguage === 'en') return originalText;
    return translations[selectedLanguage]?.text || originalText;
  };

  const availableLanguages = {
    en: 'English',
    hi: 'Hindi',
    te: 'Telugu',
    ta: 'Tamil',
    ka: 'Kannada',
    ml: 'Malayalam',
    mr: 'Marathi',
    gu: 'Gujarati',
    bn: 'Bengali',
    pa: 'Punjabi',
  };

  return (
    <div className="bg-white rounded-lg border border-gray-200 overflow-hidden">
      {/* Language Tabs */}
      <div className="flex flex-wrap gap-1 border-b border-gray-200 p-2 bg-gray-50">
        {/* Original English */}
        <button
          onClick={() => onLanguageChange?.('en')}
          className={`px-3 py-1 text-sm font-medium rounded-md transition-colors
                     ${selectedLanguage === 'en' 
                       ? 'bg-blue-500 text-white' 
                       : 'bg-white text-gray-700 hover:bg-gray-100'}`}
        >
          <Globe size={14} className="inline mr-1" />
          English
        </button>

        {/* Translations */}
        {Object.entries(translations).map(([langCode, translation]) => {
          if (translation.error) return null;
          return (
            <button
              key={langCode}
              onClick={() => onLanguageChange?.(langCode)}
              className={`px-3 py-1 text-sm font-medium rounded-md transition-colors
                         ${selectedLanguage === langCode 
                           ? 'bg-blue-500 text-white' 
                           : 'bg-white text-gray-700 hover:bg-gray-100'}`}
            >
              {availableLanguages[langCode] || langCode}
            </button>
          );
        })}
      </div>

      {/* Content */}
      <div className="p-4 relative">
        <p className="text-gray-800 whitespace-pre-wrap leading-relaxed text-sm">
          {getDisplayText()}
        </p>

        {/* Copy Button */}
        <button
          onClick={() => handleCopy(selectedLanguage)}
          className="absolute top-4 right-4 p-2 hover:bg-gray-100 rounded-md 
                   transition-colors"
          title="Copy to clipboard"
        >
          {copiedLanguage === selectedLanguage ? (
            <Check size={18} className="text-green-600" />
          ) : (
            <Copy size={18} className="text-gray-600" />
          )}
        </button>
      </div>

      {/* Translation Errors */}
      {Object.entries(translations).map(([langCode, translation]) => {
        if (!translation.error) return null;
        return (
          <div key={langCode} className="p-3 bg-yellow-50 border-t border-yellow-200">
            <p className="text-sm text-yellow-800">
              {translation.language}: {translation.error}
            </p>
          </div>
        );
      })}
    </div>
  );
};

export default TranslationDisplay;
```

---

## Part 2: Verification Components

### 3. VerificationPanel Component

**File**: `FRONTEND/src/components/VerificationPanel.jsx`

```jsx
import React, { useState } from 'react';
import { CheckCircle, XCircle, Edit2, AlertCircle, Star, Loader } from 'lucide-react';

const VerificationPanel = ({ 
  response,
  verificationId,
  onApprove,
  onReject,
  onModify,
  loading = false 
}) => {
  const [action, setAction] = useState(null); // 'approve', 'reject', 'modify'
  const [modifiedText, setModifiedText] = useState(response?.answer || '');
  const [satisfaction, setSatisfaction] = useState(5);
  const [notes, setNotes] = useState('');
  const [submitting, setSubmitting] = useState(false);

  const handleApprove = async () => {
    setSubmitting(true);
    try {
      await onApprove?.(verificationId, satisfaction, notes);
    } catch (err) {
      console.error('Error approving response:', err);
    }
    setSubmitting(false);
  };

  const handleReject = async () => {
    setSubmitting(true);
    try {
      await onReject?.(verificationId, notes);
    } catch (err) {
      console.error('Error rejecting response:', err);
    }
    setSubmitting(false);
  };

  const handleModify = async () => {
    setSubmitting(true);
    try {
      await onModify?.(verificationId, modifiedText, satisfaction, notes);
    } catch (err) {
      console.error('Error modifying response:', err);
    }
    setSubmitting(false);
  };

  if (!response || !verificationId) return null;

  return (
    <div className="bg-blue-50 border border-blue-200 rounded-lg p-4 space-y-4">
      {/* Header */}
      <div className="flex items-start justify-between">
        <div className="flex items-start gap-3">
          <AlertCircle size={20} className="text-blue-600 mt-0.5" />
          <div>
            <h3 className="font-semibold text-gray-900">
              Verification Required
            </h3>
            <p className="text-sm text-gray-600 mt-1">
              Please review the response below and confirm its accuracy
            </p>
          </div>
        </div>
      </div>

      {/* Original Response */}
      {action !== 'modify' && (
        <div className="bg-white rounded border border-gray-200 p-3">
          <p className="text-sm font-medium text-gray-700 mb-2">Original Response:</p>
          <p className="text-sm text-gray-800 whitespace-pre-wrap">
            {response.answer}
          </p>
        </div>
      )}

      {/* Modify Mode */}
      {action === 'modify' && (
        <div className="space-y-2">
          <label className="block text-sm font-medium text-gray-700">
            Edit Response:
          </label>
          <textarea
            value={modifiedText}
            onChange={(e) => setModifiedText(e.target.value)}
            className="w-full p-3 border border-gray-300 rounded-lg focus:ring-2 
                     focus:ring-blue-500 focus:border-transparent resize-none"
            rows="6"
            placeholder="Edit the response text here..."
          />
        </div>
      )}

      {/* Satisfaction Rating */}
      <div className="bg-white rounded border border-gray-200 p-3">
        <label className="block text-sm font-medium text-gray-700 mb-2">
          Satisfaction Rating:
        </label>
        <div className="flex gap-1">
          {[1, 2, 3, 4, 5].map((star) => (
            <button
              key={star}
              onClick={() => setSatisfaction(star)}
              className="p-1 hover:bg-gray-100 rounded transition-colors"
            >
              <Star
                size={20}
                className={`transition-colors ${
                  star <= satisfaction
                    ? 'fill-yellow-400 text-yellow-400'
                    : 'text-gray-300'
                }`}
              />
            </button>
          ))}
        </div>
      </div>

      {/* Notes */}
      <div className="bg-white rounded border border-gray-200 p-3">
        <label className="block text-sm font-medium text-gray-700 mb-2">
          Notes (optional):
        </label>
        <textarea
          value={notes}
          onChange={(e) => setNotes(e.target.value)}
          className="w-full p-3 border border-gray-300 rounded-lg focus:ring-2 
                   focus:ring-blue-500 focus:border-transparent resize-none"
          rows="2"
          placeholder="Add any comments or feedback..."
        />
      </div>

      {/* Actions */}
      <div className="flex gap-2 flex-wrap">
        {action === null ? (
          <>
            <button
              onClick={() => setAction('approve')}
              disabled={submitting || loading}
              className="flex items-center gap-2 px-4 py-2 bg-green-500 text-white 
                       rounded-lg hover:bg-green-600 disabled:opacity-50 
                       disabled:cursor-not-allowed transition-colors"
            >
              <CheckCircle size={18} />
              Approve
            </button>

            <button
              onClick={() => setAction('reject')}
              disabled={submitting || loading}
              className="flex items-center gap-2 px-4 py-2 bg-red-500 text-white 
                       rounded-lg hover:bg-red-600 disabled:opacity-50 
                       disabled:cursor-not-allowed transition-colors"
            >
              <XCircle size={18} />
              Reject
            </button>

            <button
              onClick={() => {
                setAction('modify');
                setModifiedText(response.answer);
              }}
              disabled={submitting || loading}
              className="flex items-center gap-2 px-4 py-2 bg-yellow-500 text-white 
                       rounded-lg hover:bg-yellow-600 disabled:opacity-50 
                       disabled:cursor-not-allowed transition-colors"
            >
              <Edit2 size={18} />
              Modify
            </button>
          </>
        ) : (
          <>
            <button
              onClick={() => {
                if (action === 'approve') handleApprove();
                else if (action === 'reject') handleReject();
                else if (action === 'modify') handleModify();
              }}
              disabled={submitting || loading}
              className="flex items-center gap-2 px-4 py-2 bg-blue-500 text-white 
                       rounded-lg hover:bg-blue-600 disabled:opacity-50 
                       disabled:cursor-not-allowed transition-colors"
            >
              {submitting ? (
                <Loader size={18} className="animate-spin" />
              ) : null}
              Confirm {action === 'approve' ? 'Approval' : action === 'reject' ? 'Rejection' : 'Modification'}
            </button>

            <button
              onClick={() => {
                setAction(null);
                setSatisfaction(5);
                setNotes('');
                setModifiedText(response.answer);
              }}
              disabled={submitting}
              className="px-4 py-2 bg-gray-300 text-gray-700 rounded-lg 
                       hover:bg-gray-400 disabled:opacity-50 transition-colors"
            >
              Cancel
            </button>
          </>
        )}
      </div>
    </div>
  );
};

export default VerificationPanel;
```

### 4. VerificationHistory Component

**File**: `FRONTEND/src/components/VerificationHistory.jsx`

```jsx
import React, { useState, useEffect } from 'react';
import { Calendar, CheckCircle, XCircle, Edit2, Loader } from 'lucide-react';
import { api } from '../services/api';

const VerificationHistory = ({ userId }) => {
  const [history, setHistory] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    fetchHistory();
  }, [userId]);

  const fetchHistory = async () => {
    try {
      setLoading(true);
      const response = await api.get(`/api/verification/history/${userId}`);
      setHistory(response.data);
      setError(null);
    } catch (err) {
      setError(err.response?.data?.detail || 'Failed to load history');
      console.error('Error fetching verification history:', err);
    } finally {
      setLoading(false);
    }
  };

  if (loading) {
    return (
      <div className="flex items-center justify-center py-8">
        <Loader size={24} className="animate-spin text-blue-600" />
      </div>
    );
  }

  if (error) {
    return (
      <div className="bg-red-50 border border-red-200 rounded-lg p-4">
        <p className="text-sm text-red-800">{error}</p>
      </div>
    );
  }

  if (!history) return null;

  const getStatusIcon = (status) => {
    switch (status) {
      case 'approved':
        return <CheckCircle size={18} className="text-green-600" />;
      case 'rejected':
        return <XCircle size={18} className="text-red-600" />;
      case 'modified':
        return <Edit2 size={18} className="text-yellow-600" />;
      default:
        return null;
    }
  };

  const getStatusColor = (status) => {
    switch (status) {
      case 'approved':
        return 'bg-green-50 border-green-200';
      case 'rejected':
        return 'bg-red-50 border-red-200';
      case 'modified':
        return 'bg-yellow-50 border-yellow-200';
      default:
        return 'bg-gray-50 border-gray-200';
    }
  };

  return (
    <div className="space-y-4">
      {/* Summary */}
      <div className="grid grid-cols-4 gap-4">
        <div className="bg-blue-50 rounded-lg p-4">
          <p className="text-sm text-gray-600">Total</p>
          <p className="text-2xl font-bold text-blue-600">{history.total}</p>
        </div>
        <div className="bg-green-50 rounded-lg p-4">
          <p className="text-sm text-gray-600">Approved</p>
          <p className="text-2xl font-bold text-green-600">
            {history.status_counts?.approved || 0}
          </p>
        </div>
        <div className="bg-red-50 rounded-lg p-4">
          <p className="text-sm text-gray-600">Rejected</p>
          <p className="text-2xl font-bold text-red-600">
            {history.status_counts?.rejected || 0}
          </p>
        </div>
        <div className="bg-yellow-50 rounded-lg p-4">
          <p className="text-sm text-gray-600">Avg Satisfaction</p>
          <p className="text-2xl font-bold text-yellow-600">
            {history.average_satisfaction?.toFixed(1) || 'N/A'}
          </p>
        </div>
      </div>

      {/* Recent Verifications */}
      <div>
        <h3 className="font-semibold text-gray-900 mb-3">Recent Verifications</h3>
        <div className="space-y-2">
          {history.recent?.map((verification) => (
            <div
              key={verification.id}
              className={`border rounded-lg p-3 flex items-start justify-between ${getStatusColor(
                verification.status
              )}`}
            >
              <div className="flex-1">
                <div className="flex items-center gap-2">
                  {getStatusIcon(verification.status)}
                  <p className="text-sm font-medium text-gray-900">
                    {verification.query}
                  </p>
                </div>
                {verification.verified_at && (
                  <div className="flex items-center gap-1 mt-1 text-xs text-gray-600">
                    <Calendar size={14} />
                    {new Date(verification.verified_at).toLocaleDateString()}
                  </div>
                )}
              </div>
              {verification.satisfaction && (
                <div className="flex items-center gap-1">
                  <span className="text-lg">{'⭐'.repeat(verification.satisfaction)}</span>
                </div>
              )}
            </div>
          ))}
        </div>
      </div>
    </div>
  );
};

export default VerificationHistory;
```

---

## Part 3: ChatInterface Integration

### 5. Updated ChatInterface Component

**File**: `FRONTEND/src/components/ChatInterface.jsx` (Updated sections)

```jsx
import React, { useState, useRef, useEffect } from 'react';
import { Send, Loader, AlertCircle } from 'lucide-react';
import LanguageSelector from './LanguageSelector';
import TranslationDisplay from './TranslationDisplay';
import VerificationPanel from './VerificationPanel';
import { api } from '../services/api';
import { useChat } from '../context/ChatContext';

export const ChatInterface = ({ documentIds }) => {
  const { messages, addMessage } = useChat();
  const [input, setInput] = useState('');
  const [loading, setLoading] = useState(false);
  const [selectedLanguages, setSelectedLanguages] = useState(['en']);
  const [queryLanguage, setQueryLanguage] = useState('en');
  const [requireVerification, setRequireVerification] = useState(false);
  const [detectedLanguage, setDetectedLanguage] = useState(null);
  const [currentResponse, setCurrentResponse] = useState(null);
  const [currentVerificationId, setCurrentVerificationId] = useState(null);
  const [error, setError] = useState(null);
  const inputRef = useRef(null);

  const handleSendMessage = async () => {
    if (!input.trim() || loading) return;

    const userMessage = input.trim();
    setInput('');
    setError(null);

    try {
      setLoading(true);

      // Call chat endpoint with language and verification options
      const response = await api.post('/api/analysis/chat', {
        query: userMessage,
        doc_ids: documentIds,
        query_language: queryLanguage,
        response_languages: selectedLanguages,
        require_human_verification: requireVerification,
        search_method: 'hybrid',
      });

      // Store response
      const chatResponse = response.data;
      setDetectedLanguage(chatResponse.detected_language);
      setCurrentResponse(chatResponse);
      setCurrentVerificationId(chatResponse.verification_id);

      // Add to chat history
      addMessage({
        role: 'user',
        content: userMessage,
        language: queryLanguage,
      });

      addMessage({
        role: 'assistant',
        content: chatResponse.answer,
        citations: chatResponse.citations,
        translations: chatResponse.translations,
        verificationId: chatResponse.verification_id,
        requiresVerification: chatResponse.requires_verification,
      });
    } catch (err) {
      setError(err.response?.data?.detail || 'Failed to send message');
      console.error('Chat error:', err);
    } finally {
      setLoading(false);
      inputRef.current?.focus();
    }
  };

  const handleApproveVerification = async (verificationId, satisfaction, notes) => {
    try {
      await api.post(`/api/verification/${verificationId}/submit`, {
        verification_id: verificationId,
        action: 'approve',
        satisfaction_rating: satisfaction,
        verification_notes: notes,
      });

      setCurrentVerificationId(null);
      setCurrentResponse(null);
    } catch (err) {
      setError(err.response?.data?.detail || 'Failed to approve');
      console.error('Approval error:', err);
    }
  };

  const handleRejectVerification = async (verificationId, notes) => {
    try {
      await api.post(`/api/verification/${verificationId}/submit`, {
        verification_id: verificationId,
        action: 'reject',
        verification_notes: notes,
      });

      setCurrentVerificationId(null);
      setCurrentResponse(null);
    } catch (err) {
      setError(err.response?.data?.detail || 'Failed to reject');
      console.error('Rejection error:', err);
    }
  };

  const handleModifyVerification = async (verificationId, modifiedText, satisfaction, notes) => {
    try {
      await api.post(`/api/verification/${verificationId}/submit`, {
        verification_id: verificationId,
        action: 'modify',
        verified_response: modifiedText,
        satisfaction_rating: satisfaction,
        verification_notes: notes,
      });

      setCurrentVerificationId(null);
      setCurrentResponse(null);
    } catch (err) {
      setError(err.response?.data?.detail || 'Failed to modify');
      console.error('Modification error:', err);
    }
  };

  return (
    <div className="flex flex-col h-full bg-white rounded-lg shadow">
      {/* Header with Language Selector */}
      <div className="border-b border-gray-200 p-4 space-y-3">
        <div className="flex items-center justify-between">
          <h3 className="font-semibold text-gray-900">Chat with Documents</h3>
          {detectedLanguage && detectedLanguage !== 'en' && (
            <span className="text-sm text-blue-600">
              Detected: {detectedLanguage.toUpperCase()}
            </span>
          )}
        </div>

        {/* Language Selectors */}
        <div className="grid grid-cols-2 gap-3">
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">
              Query Language:
            </label>
            <LanguageSelector
              selectedLanguages={[queryLanguage]}
              onLanguageChange={(langs) => setQueryLanguage(langs[0] || 'en')}
              variant="query"
            />
          </div>
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">
              Response Languages:
            </label>
            <LanguageSelector
              selectedLanguages={selectedLanguages}
              onLanguageChange={setSelectedLanguages}
              variant="response"
            />
          </div>
        </div>

        {/* Verification Toggle */}
        <label className="flex items-center gap-2 cursor-pointer">
          <input
            type="checkbox"
            checked={requireVerification}
            onChange={(e) => setRequireVerification(e.target.checked)}
            className="rounded border-gray-300"
          />
          <span className="text-sm text-gray-700">
            Require human verification of responses
          </span>
        </label>
      </div>

      {/* Messages Area */}
      <div className="flex-1 overflow-y-auto p-4 space-y-4">
        {messages.map((msg, idx) => (
          <div key={idx} className={`flex ${msg.role === 'user' ? 'justify-end' : 'justify-start'}`}>
            <div
              className={`max-w-2xl rounded-lg p-4 ${
                msg.role === 'user'
                  ? 'bg-blue-500 text-white'
                  : 'bg-gray-100 text-gray-900'
              }`}
            >
              <p className="text-sm">{msg.content}</p>

              {/* Translation Display */}
              {msg.translations && Object.keys(msg.translations).length > 0 && (
                <div className="mt-3 border-t border-gray-300 pt-3">
                  <TranslationDisplay
                    originalText={msg.content}
                    translations={msg.translations}
                    selectedLanguage={selectedLanguages[0] || 'en'}
                    onLanguageChange={() => {}}
                  />
                </div>
              )}

              {/* Verification Status */}
              {msg.requiresVerification && (
                <p className="text-xs mt-2 opacity-75">
                  ⏳ Awaiting verification...
                </p>
              )}
            </div>
          </div>
        ))}
        {loading && (
          <div className="flex items-center gap-2 text-gray-600">
            <Loader size={16} className="animate-spin" />
            <span className="text-sm">Generating response...</span>
          </div>
        )}
      </div>

      {/* Verification Panel */}
      {currentResponse && currentVerificationId && (
        <div className="border-t border-gray-200 p-4">
          <VerificationPanel
            response={currentResponse}
            verificationId={currentVerificationId}
            onApprove={handleApproveVerification}
            onReject={handleRejectVerification}
            onModify={handleModifyVerification}
            loading={loading}
          />
        </div>
      )}

      {/* Error Display */}
      {error && (
        <div className="border-t border-red-200 bg-red-50 p-4 flex items-start gap-3">
          <AlertCircle size={18} className="text-red-600 mt-0.5" />
          <p className="text-sm text-red-800">{error}</p>
        </div>
      )}

      {/* Input Area */}
      <div className="border-t border-gray-200 p-4">
        <div className="flex gap-2">
          <input
            ref={inputRef}
            type="text"
            value={input}
            onChange={(e) => setInput(e.target.value)}
            onKeyPress={(e) => e.key === 'Enter' && handleSendMessage()}
            placeholder="Ask a question about the documents..."
            disabled={loading}
            className="flex-1 px-4 py-2 border border-gray-300 rounded-lg 
                     focus:ring-2 focus:ring-blue-500 focus:border-transparent
                     disabled:bg-gray-100"
          />
          <button
            onClick={handleSendMessage}
            disabled={loading || !input.trim()}
            className="px-4 py-2 bg-blue-500 text-white rounded-lg hover:bg-blue-600
                     disabled:opacity-50 disabled:cursor-not-allowed transition-colors
                     flex items-center gap-2"
          >
            {loading ? (
              <Loader size={18} className="animate-spin" />
            ) : (
              <Send size={18} />
            )}
          </button>
        </div>
      </div>
    </div>
  );
};

export default ChatInterface;
```

---

## Part 4: Context Integration

### 6. Update ChatContext

**File**: `FRONTEND/src/context/ChatContext.jsx` (Add language & verification)

```jsx
import React, { createContext, useContext, useState } from 'react';

const ChatContext = createContext();

export const ChatProvider = ({ children }) => {
  const [messages, setMessages] = useState([]);
  const [sessionId, setSessionId] = useState(null);
  const [languages, setLanguages] = useState({
    query: 'en',
    response: ['en'],
  });
  const [verifications, setVerifications] = useState({
    pending: [],
    current: null,
  });

  const addMessage = (message) => {
    setMessages((prev) => [...prev, { ...message, id: Date.now() }]);
  };

  const updateMessage = (messageId, updates) => {
    setMessages((prev) =>
      prev.map((msg) =>
        msg.id === messageId ? { ...msg, ...updates } : msg
      )
    );
  };

  const clearMessages = () => {
    setMessages([]);
    setSessionId(null);
  };

  const addVerification = (verification) => {
    setVerifications((prev) => ({
      ...prev,
      pending: [...prev.pending, verification],
    }));
  };

  const removeVerification = (verificationId) => {
    setVerifications((prev) => ({
      ...prev,
      pending: prev.pending.filter((v) => v.id !== verificationId),
    }));
  };

  return (
    <ChatContext.Provider
      value={{
        messages,
        addMessage,
        updateMessage,
        clearMessages,
        sessionId,
        setSessionId,
        languages,
        setLanguages,
        verifications,
        addVerification,
        removeVerification,
      }}
    >
      {children}
    </ChatContext.Provider>
  );
};

export const useChat = () => {
  const context = useContext(ChatContext);
  if (!context) {
    throw new Error('useChat must be used within ChatProvider');
  }
  return context;
};
```

---

## Implementation Checklist

### Step 1: Create Components
- [ ] Copy `LanguageSelector.jsx` to `FRONTEND/src/components/`
- [ ] Copy `TranslationDisplay.jsx` to `FRONTEND/src/components/`
- [ ] Copy `VerificationPanel.jsx` to `FRONTEND/src/components/`
- [ ] Copy `VerificationHistory.jsx` to `FRONTEND/src/components/`

### Step 2: Update Existing Components
- [ ] Update `ChatInterface.jsx` with new imports and integration
- [ ] Update `ChatContext.jsx` with language and verification state

### Step 3: Testing
- [ ] Test language selection
- [ ] Test response translation
- [ ] Test verification workflow (approve/reject/modify)
- [ ] Test satisfaction rating
- [ ] Test error handling

### Step 4: Styling & Polish
- [ ] Adjust colors/branding
- [ ] Test responsive design
- [ ] Test accessibility
- [ ] Add animations/transitions

---

## Common Integration Points

### API Calls
- All API calls go through `services/api.js`
- Ensure Bearer token is included in headers
- Handle 401/403 errors for re-authentication

### State Management
- Use ChatContext for session/messages
- Use component-level state for UI state
- Pass callbacks as props for verification actions

### Error Handling
- Catch API errors and show user-friendly messages
- Implement retry logic for transient failures
- Log errors to console for debugging

---

## Testing Requirements

1. **Language Detection**: Test all 9 Indian languages + English
2. **Translation**: Verify accuracy for common legal phrases
3. **Verification Flow**: Test approve → reject → modify paths
4. **Error Cases**: Handle missing translations, API failures
5. **Performance**: Ensure smooth 200-400ms API latency
6. **Accessibility**: ARIA labels, keyboard navigation

---

## Deployment Notes

- Ensure Google Translate API is accessible from frontend domain
- Set appropriate CORS headers on backend
- Cache language list to reduce API calls
- Implement request throttling for translations
- Monitor translation API usage and costs
