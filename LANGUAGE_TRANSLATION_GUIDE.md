# Language Translation System - Complete Guide

## Overview
The language translation system enables seamless multilingual support for the LEXI-CHAIN platform. Users can:
1. Query documents in any Indian language
2. Receive responses automatically translated to their preferred language
3. Select language for response display
4. Automatic language detection

## Supported Languages (9 Indian + English)

| Language | Code | Script | Example |
|----------|------|--------|---------|
| English | en | Latin | "What are the termination clauses?" |
| Hindi | hi | Devanagari | "समाप्ति खंड क्या हैं?" |
| Telugu | te | Telugu | "సమాప్తి నిబంధనలు ఏవి?" |
| Tamil | ta | Tamil | "நீக்கம் நிபந்தனைகள் என்ன?" |
| Kannada | ka | Kannada | "ಪರಿಸಮಾಪ್ತಿ ಷರತ್ತುಗಳು ಯಾವುವು?" |
| Malayalam | ml | Malayalam | "പിരിച്ചുവിടൽ വ്യവസ്ഥകൾ എന്തൊക്കെയാണ്?" |
| Marathi | mr | Devanagari | "समाप्ती खंड काय आहेत?" |
| Gujarati | gu | Gujarati | "સમાપ્તિ શરતો શું છે?" |
| Bengali | bn | Bengali | "সমাপ্তি শর্তাবলী কী?" |
| Punjabi | pa | Gurmukhi | "ਸਮਾਪ্ਤੀ ਸ਼ਰਤਾਂ ਕੀ ਹਨ?" |

## Architecture

```
User Input (Any Language)
    ↓
Language Detection
    ↓
If Non-English: Translate to English
    ↓
RAG Pipeline (English Processing)
    ↓
Generate Response (English)
    ↓
Detect Preferred Languages
    ↓
Translate to Selected Languages
    ↓
Return Response with All Translations
```

## Service Components

### 1. Language Detection (`detect_language()`)

**Method**: Script-based pattern recognition

```python
async def detect_language(text: str) -> Dict:
    """
    Detect language from text using Unicode script ranges.
    
    Returns:
    {
        "language": "hi",
        "language_name": "Hindi",
        "confidence": 0.95,
        "script": "Devanagari"
    }
    """
```

**Script Detection Logic**:
- **Devanagari** (U+0900-U+097F): Hindi, Marathi, Nepali
- **Telugu** (U+0C60-U+0C7F): Telugu
- **Tamil** (U+0B80-U+0BFF): Tamil
- **Kannada** (U+0C80-U+0CFF): Kannada
- **Malayalam** (U+0D00-U+0D7F): Malayalam
- **Bengali** (U+0980-U+09FF): Bengali, Assamese
- **Gujarati** (U+0A80-U+0AFF): Gujarati
- **Gurmukhi** (U+0A00-U+0A7F): Punjabi
- **Latin** (U+0000-U+024F): English

### 2. Text Translation (`translate_text()`)

**Method**: Google Translate API via httpx

```python
async def translate_text(
    text: str,
    target_language: str,
    source_language: str = "en"
) -> Dict:
    """
    Translate text from source to target language.
    
    Returns:
    {
        "original_text": "What are the risks?",
        "translated_text": "जोखिम क्या हैं?",
        "source_language": "en",
        "target_language": "hi",
        "confidence": 0.92
    }
    """
```

**Implementation**:
- Async HTTP requests for performance
- Fallback to source text if translation fails
- Token-efficient batch processing
- Error handling with graceful degradation

### 3. Multi-Language Translation (`translate_response_to_languages()`)

```python
async def translate_response_to_languages(
    response_text: str,
    target_languages: List[str],
    source_language: str = "en"
) -> Dict:
    """
    Translate response to multiple languages in parallel.
    
    Returns:
    {
        "original_language": "en",
        "original_text": "Response...",
        "target_languages": ["hi", "te", "ta"],
        "translations": {
            "hi": {
                "language": "Hindi",
                "text": "जवाब...",
                "error": null
            },
            "te": {
                "language": "Telugu",
                "text": "సమాధానం...",
                "error": null
            }
        }
    }
    """
```

## API Endpoints

### 1. Get Available Languages
```
GET /api/language/available

Response:
{
    "all_languages": [
        {"code": "en", "name": "English"},
        {"code": "hi", "name": "Hindi"},
        {"code": "te", "name": "Telugu"},
        ...
    ],
    "indian_languages": [
        {"code": "hi", "name": "Hindi"},
        {"code": "te", "name": "Telugu"},
        ...
    ]
}
```

### 2. Detect Language
```
POST /api/language/detect

Request:
{
    "text": "समाप्ति खंड क्या हैं?"
}

Response:
{
    "language": "hi",
    "language_name": "Hindi",
    "confidence": 0.98,
    "script": "Devanagari"
}
```

### 3. Translate Single Text
```
POST /api/language/translate

Request:
{
    "text": "What are the termination clauses?",
    "target_language": "hi",
    "source_language": "en"
}

Response:
{
    "original_text": "What are the termination clauses?",
    "translated_text": "समाप्ति खंड क्या हैं?",
    "source_language": "en",
    "target_language": "hi",
    "confidence": 0.92
}
```

### 4. Translate to Multiple Languages
```
POST /api/language/translate-multi

Request:
{
    "text": "The key risk areas are indemnification and confidentiality.",
    "target_languages": ["hi", "te", "ta"],
    "source_language": "en"
}

Response:
{
    "original_language": "en",
    "original_text": "The key risk areas...",
    "target_languages": ["hi", "te", "ta"],
    "translations": {
        "hi": {
            "language": "Hindi",
            "text": "मुख्य जोखिम क्षेत्र...",
            "error": null
        },
        "te": {
            "language": "Telugu",
            "text": "ప్రధాన ఖطरा ప్రాంతాలు...",
            "error": null
        },
        "ta": {
            "language": "Tamil",
            "text": "முக்கிய ঝুಖ್ಖ ಪ್ರದೇಶಗಳು...",
            "error": null
        }
    }
}
```

## Chat Integration

### Request with Language Support
```
POST /api/analysis/chat

{
    "query": "समाप्ति खंड क्या हैं?",
    "doc_ids": ["doc1"],
    "query_language": "hi",
    "response_languages": ["hi", "te", "en"],
    "search_method": "hybrid"
}
```

### Response with Translations
```json
{
    "answer": "The termination clauses include...",
    "citations": [...],
    "session_id": "session_id",
    "detected_language": "hi",
    "translations": {
        "hi": {
            "language": "Hindi",
            "language_code": "hi",
            "text": "समाप्ति खंड में शामिल हैं...",
            "error": null
        },
        "te": {
            "language": "Telugu",
            "language_code": "te",
            "text": "సమాప్తి నిబంధనలలో ఉన్నవి...",
            "error": null
        }
    }
}
```

## Workflow Scenarios

### Scenario 1: Hindi Query → Multiple Language Response
```
1. User submits query in Hindi:
   "अनुबंध का मुख्य उद्देश्य क्या है?"

2. System detects: Language = Hindi

3. Automatic translation to English:
   "What is the main purpose of the contract?"

4. RAG pipeline processes in English

5. Response generated in English:
   "The main purpose is to establish..."

6. User requested translations: ["hi", "en"]

7. Translations generated:
   - Hindi: "मुख्य उद्देश्य स्थापित करना है..."
   - English: "The main purpose is to establish..."

8. Response returned with all translations

9. Frontend displays user's preferred language
```

### Scenario 2: Automatic Language Detection for Response
```
1. User submits query in Telugu:
   "చేతిలో ఏ నిబంధనలు ఉన్నాయి?"

2. System auto-detects: Language = Telugu

3. Translate to English for processing

4. Process and generate response

5. User didn't specify response_languages
   → Default to original language + English

6. Generate translations:
   - Telugu: "చేతిలో నిబంధనలు ఉన్నాయి..."
   - English: "The contract has terms..."

7. Return both versions
```

### Scenario 3: English Query with Multiple Translations
```
1. User submits query in English:
   "What are the confidentiality clauses?"

2. System detects: Language = English

3. Process normally (no translation needed)

4. User requested response_languages:
   ["en", "hi", "ta"]

5. Generate response in English:
   "The confidentiality clauses state..."

6. Translate to Hindi and Tamil:
   - Hindi: "गोपनीयता खंड कहते हैं..."
   - Tamil: "ரகசியத் தன்மை நிபந்தனைகள் கூறுகின்றன..."

7. Return all three language versions
```

## Language Detection Algorithm

```python
def detect_language_from_text(text: str) -> str:
    """
    Detect language based on Unicode script ranges.
    
    Priority order:
    1. Check for Devanagari script (Hindi, Marathi)
    2. Check for Telugu script
    3. Check for Tamil script
    4. Check for Kannada script
    5. Check for Malayalam script
    6. Check for Bengali script
    7. Check for Gujarati script
    8. Check for Gurmukhi script
    9. Default to English
    """
    
    script_ranges = {
        'hi': (0x0900, 0x097F),      # Devanagari
        'te': (0x0C60, 0x0C7F),      # Telugu
        'ta': (0x0B80, 0x0BFF),      # Tamil
        'ka': (0x0C80, 0x0CFF),      # Kannada
        'ml': (0x0D00, 0x0D7F),      # Malayalam
        'mr': (0x0900, 0x097F),      # Marathi (Devanagari)
        'gu': (0x0A80, 0x0AFF),      # Gujarati
        'bn': (0x0980, 0x09FF),      # Bengali
        'pa': (0x0A00, 0x0A7F),      # Punjabi
    }
    
    # Count characters in each script
    char_counts = {lang: 0 for lang in script_ranges}
    
    for char in text:
        code = ord(char)
        for lang, (start, end) in script_ranges.items():
            if start <= code <= end:
                char_counts[lang] += 1
    
    # Return language with highest count
    if max(char_counts.values()) > 0:
        return max(char_counts, key=char_counts.get)
    
    return 'en'  # Default to English
```

## Translation Performance

```
Metrics (per 1000 characters):
- Detection time: 2-5ms
- Single translation: 200-400ms (API latency)
- Batch translation (5 languages): 400-800ms
- Language option retrieval: 1-2ms

Optimization:
- Batch translations in parallel with asyncio
- Cache language options list
- Cache detection results for duplicate inputs
- Implement request throttling per user
```

## Frontend Integration

### Chat Interface Updates
```jsx
<ChatInterface>
  <QueryLanguageSelector
    selectedLanguage="hi"
    availableLanguages={languages}
    onLanguageChange={handleLanguageChange}
  />
  
  <ChatInput
    placeholder="Type your question..."
    detectedLanguage={detectedLanguage}
  />
  
  <ResponsePanel
    response={response}
    selectedLanguage="hi"
    availableTranslations={Object.keys(response.translations)}
    onTranslationSelect={handleTranslationSelect}
  />
  
  <LanguageToggle
    currentLanguage="hi"
    availableLanguages={response.translations}
    onToggle={handleLanguageToggle}
  />
</ChatInterface>
```

### State Management
```javascript
// In ChatContext
{
  language: {
    query_language: "en",
    response_languages: ["en"],
    detected_language: null,
    available_languages: [],
    loading: false
  }
}
```

### Language Display Component
```jsx
<TranslationDisplay
  originalText={response.answer}
  translations={response.translations}
  selectedLanguage={selectedLanguage}
  onLanguageChange={setSelectedLanguage}
/>
```

## Error Handling

```python
# Language not supported
{
    "status_code": 400,
    "detail": "Language 'xx' not supported"
}

# Translation failed but response returned
{
    "language": "hi",
    "text": null,
    "error": "Translation service temporarily unavailable"
}

# Detection confidence too low
{
    "language": "en",
    "confidence": 0.45,
    "note": "Low confidence detection. Assumed English."
}

# API rate limit
{
    "status_code": 429,
    "detail": "Too many translation requests. Please retry later."
}
```

## Security & Privacy

1. **Data Privacy**: Translations sent to Google Translate API
   - User should be aware of data being sent
   - Follow GDPR/privacy regulations
   - Option to disable translations

2. **Rate Limiting**: Prevent abuse
   - 30 requests per minute per user
   - 100 requests per minute per IP

3. **Input Validation**:
   - Max 5000 characters per request
   - Max 10 target languages per request
   - Prevent injection attacks

## Monitoring

```python
metrics = {
    "total_detections": int,
    "detection_accuracy": float,      # % correct vs verified
    "total_translations": int,
    "translation_errors": int,
    "avg_detection_time_ms": float,
    "avg_translation_time_ms": float,
    "language_distribution": Dict[str, int],
    "unsupported_language_attempts": int,
}
```

## Best Practices

1. **Auto-Detection**
   - Always detect query language
   - Show detected language to user
   - Allow user override if detection wrong

2. **Translation Management**
   - Cache frequent translations
   - Batch translate when possible
   - Show translation status to user

3. **Language Selection**
   - Remember user's preferred languages
   - Provide quick-select buttons for common languages
   - Allow custom language combinations

4. **Graceful Degradation**
   - If translation fails, return original language
   - Don't block chat if translation unavailable
   - Notify user of translation issues

5. **Performance**
   - Lazy-load language options
   - Don't translate unless requested
   - Parallel translate multiple languages
   - Implement caching strategy

## Future Enhancements

1. **Advanced Language Support**
   - Expand to 50+ languages globally
   - Support regional dialects
   - Detect language variants

2. **Intelligent Caching**
   - ML-based cache prediction
   - Semantic translation caching
   - Frequent phrase caching

3. **Custom Translation**
   - Allow users to build glossaries
   - Store user translation preferences
   - Domain-specific terminology

4. **Real-time Translation**
   - Stream translation as response generates
   - Live translation during typing
   - Continuous translation updates

5. **Quality Metrics**
   - User feedback on translations
   - Quality scoring model
   - Automatic quality improvement
