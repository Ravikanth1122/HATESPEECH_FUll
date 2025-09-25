from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import os
from transformers import pipeline
import whisper
from langdetect import detect, detect_langs, DetectorFactory
import tempfile
import re

DetectorFactory.seed = 0

app = FastAPI(title='Hate Speech API (FastAPI)')

# Add CORS middleware
# Configure CORS to explicitly allow the React dev server
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://127.0.0.1:3000",
    ],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load the hate speech classifier (multilingual)
classifier = pipeline('text-classification', model='textdetox/xlmr-large-toxicity-classifier-v2')

# Load the Whisper model for audio transcription
whisper_model = whisper.load_model('small')

class TextIn(BaseModel):
    text: str

def detect_language(text: str):
    """
    Enhanced language detection with multiple fallback methods
    """
    if not text or not text.strip():
        return 'unknown'
    
    # Clean the text
    clean_text = text.strip()
    
    # If text is too short, return unknown
    if len(clean_text) < 3:
        return 'unknown'
    
    # Language mapping for better display names
    language_names = {
        'en': 'English',
        'es': 'Spanish', 
        'fr': 'French',
        'de': 'German',
        'it': 'Italian',
        'pt': 'Portuguese',
        'ru': 'Russian',
        'ja': 'Japanese',
        'ko': 'Korean',
        'zh': 'Chinese',
        'ar': 'Arabic',
        'hi': 'Hindi',
        'ur': 'Urdu',
        'bn': 'Bengali',
        'tr': 'Turkish',
        'pl': 'Polish',
        'nl': 'Dutch',
        'sv': 'Swedish',
        'da': 'Danish',
        'no': 'Norwegian',
        'fi': 'Finnish',
        'cs': 'Czech',
        'sk': 'Slovak',
        'hu': 'Hungarian',
        'ro': 'Romanian',
        'bg': 'Bulgarian',
        'hr': 'Croatian',
        'sr': 'Serbian',
        'sl': 'Slovenian',
        'et': 'Estonian',
        'lv': 'Latvian',
        'lt': 'Lithuanian',
        'el': 'Greek',
        'he': 'Hebrew',
        'th': 'Thai',
        'vi': 'Vietnamese',
        'id': 'Indonesian',
        'ms': 'Malay',
        'tl': 'Filipino',
        'uk': 'Ukrainian',
        'be': 'Belarusian',
        'mk': 'Macedonian',
        'sq': 'Albanian',
        'mt': 'Maltese',
        'is': 'Icelandic',
        'ga': 'Irish',
        'cy': 'Welsh',
        'eu': 'Basque',
        'ca': 'Catalan',
        'gl': 'Galician',
        'fa': 'Persian',
        'sw': 'Swahili',
        'am': 'Amharic',
        'zu': 'Zulu',
        'af': 'Afrikaans',
        'ta': 'Tamil',
        'te': 'Telugu',
        'ml': 'Malayalam',
        'kn': 'Kannada',
        'gu': 'Gujarati',
        'pa': 'Punjabi',
        'or': 'Odia',
        'as': 'Assamese',
        'ne': 'Nepali',
        'si': 'Sinhala',
        'my': 'Burmese',
        'km': 'Khmer',
        'lo': 'Lao',
        'ka': 'Georgian',
        'hy': 'Armenian',
        'az': 'Azerbaijani',
        'kk': 'Kazakh',
        'ky': 'Kyrgyz',
        'uz': 'Uzbek',
        'tg': 'Tajik',
        'mn': 'Mongolian',
        'bo': 'Tibetan',
        'dz': 'Dzongkha'
    }
    
    # Helper: quick ASCII/English heuristic for very short inputs
    def is_short_ascii_english(sample: str) -> bool:
        if not sample:
            return False
        if len(sample) <= 12 and re.fullmatch(r"[A-Za-z\s'.,!?-]+", sample):
            # Contains some English-like tokens
            english_markers = [
                'hello', 'hi', 'ok', 'yes', 'no', 'please', 'thanks', 'thank',
                'how', 'are', 'you', 'good', 'morning', 'evening'
            ]
            lowered = sample.lower()
            return any(token in lowered for token in english_markers)
        return False

    if is_short_ascii_english(clean_text):
        return 'English (likely)'

    # Method 1: Try langdetect with probability threshold
    try:
        candidates = detect_langs(clean_text)
        if candidates:
            top = candidates[0]
            lang_code = top.lang
            prob = getattr(top, 'prob', 0.0)
            # Lower confidence threshold for Finnish
            if lang_code == 'fi':
                min_conf = 0.50
            else:
                # Require higher confidence for short inputs
                min_conf = 0.80 if len(clean_text) < 25 else 0.60
            if prob >= min_conf:
                return language_names.get(lang_code, lang_code)
    except Exception:
        pass

    # Additional heuristic for Finnish special characters
    try:
        if re.search(r'[äöåÄÖÅ]', clean_text):
            return 'Finnish'
    except Exception:
        pass
    
    # Method 2: Character-based detection for common scripts
    try:
        # Check for Arabic script
        if re.search(r'[\u0600-\u06FF]', clean_text):
            return 'Arabic'
        
        # Check for Chinese characters
        if re.search(r'[\u4e00-\u9fff]', clean_text):
            return 'Chinese'
        
        # Check for Japanese (Hiragana, Katakana, Kanji)
        if re.search(r'[\u3040-\u309f\u30a0-\u30ff\u4e00-\u9fff]', clean_text):
            return 'Japanese'
        
        # Check for Korean
        if re.search(r'[\uac00-\ud7af\u1100-\u11ff\u3130-\u318f]', clean_text):
            return 'Korean'
        
        # Check for Cyrillic script
        if re.search(r'[\u0400-\u04ff]', clean_text):
            return 'Cyrillic (Russian/Eastern European)'
        
        # Check for Devanagari script (Hindi, Sanskrit, etc.)
        if re.search(r'[\u0900-\u097f]', clean_text):
            return 'Hindi/Devanagari'

        # Check for Telugu
        if re.search(r'[\u0C00-\u0C7F]', clean_text):
            return 'Telugu'

        # Check for Tamil
        if re.search(r'[\u0B80-\u0BFF]', clean_text):
            return 'Tamil'

        # Check for Kannada
        if re.search(r'[\u0C80-\u0CFF]', clean_text):
            return 'Kannada'

        # Check for Malayalam
        if re.search(r'[\u0D00-\u0D7F]', clean_text):
            return 'Malayalam'

        # Check for Bengali
        if re.search(r'[\u0980-\u09FF]', clean_text):
            return 'Bengali'
        
        # Check for Thai
        if re.search(r'[\u0e00-\u0e7f]', clean_text):
            return 'Thai'
        
        # Check for Hebrew
        if re.search(r'[\u0590-\u05ff]', clean_text):
            return 'Hebrew'
        
        # Check for Greek
        if re.search(r'[\u0370-\u03ff]', clean_text):
            return 'Greek'
            
    except Exception:
        pass
    
    # Method 3: Romanized Indian language heuristics (keyword-based)
    try:
        text_lower = clean_text.lower()
        # Normalize repeated spaces and apostrophes
        text_lower = re.sub(r"\s+", " ", text_lower)

        romanized_markers = {
            'Hindi': [
                'namaste', 'kaise ho', 'kaisi ho', 'kya haal', 'theek hai', 'accha',
                'shukriya', 'dhanyavaad', 'aap kaise', 'aap kaisey'
            ],
            'Urdu': [
                'assalamualaikum', 'assalamu alaikum', 'adaab', 'kaise ho', 'theek ho', 'shukriya'
            ],
            'Telugu': [
                'ela unnaru', 'ela unnavu', 'bagunnara', 'bagunnava', 'namaskaram', 'meeru', 'nenu'
            ],
            'Tamil': [
                'vanakkam', 'eppadi irukke', 'eppadi irukkinga', 'epdi irukkinga', 'saptingala', 'seri', 'nanri'
            ],
            'Kannada': [
                'namaskara', 'hegiddira', 'channagiddira', 'channagi idiya', 'sari', 'dhanyavaadagalu'
            ],
            'Malayalam': [
                'namaskaram', 'sukhamano', 'sheri', 'nanni', 'ningal', 'evide'
            ],
            'Bengali': [
                'namaskar', 'kemon acho', 'kemon asho', 'bhalo', 'dhonnobad', 'tumi', 'apni'
            ],
            'Marathi': [
                'namaskar', 'kasa ahes', 'kashi ahes', 'bara aahe', 'dhanyavad', 'tumhi', 'tu'
            ],
            'Gujarati': [
                'kem cho', 'su che', 'saru', 'aabhar', 'tame', 'hu'
            ],
            'Punjabi': [
                'sat sri akaal', 'sat shri akal', 'ki haal', 'tusi', 'hanji', 'shukriya', 'theek aa'
            ],
            'Odia': [
                'namaskar', 'kemiti achha', 'kemiti achanti', 'bhal achhi', 'dhanyabad', 'tume', 'apana'
            ],
            'Assamese': [
                'namaskar', 'kene aso', 'bhaal', 'apuni', 'tumi', 'dhonyobad'
            ],
            'Finnish': [
                'hei', 'moi', 'terve', 'kiitos', 'hyvää', 'päivää', 'näkemiin', 'kiitos paljon', 'moro', 'hei hei'
            ],
        }

        match_counts = {}
        for lang_name, keywords in romanized_markers.items():
            count = sum(1 for kw in keywords if kw in text_lower)
            if count:
                match_counts[lang_name] = count

        if match_counts:
            # Choose language with maximum matches; require at least 1 strong hit
            detected_lang = max(match_counts, key=match_counts.get)
            return detected_lang + " (romanized likely)"
    except Exception:
        pass
    
    # Method 4: Simple pattern matching for common words
    try:
        text_lower = clean_text.lower()
        
        # English common words
        english_words = ['the', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for', 'of', 'with', 'by', 'is', 'are', 'was', 'were', 'be', 'been', 'have', 'has', 'had', 'do', 'does', 'did', 'will', 'would', 'could', 'should']
        if any(word in text_lower for word in english_words[:10]):
            return 'English (likely)'
        
        # Spanish common words
        spanish_words = ['el', 'la', 'de', 'que', 'y', 'a', 'en', 'un', 'es', 'se', 'no', 'te', 'lo', 'le', 'da', 'su', 'por', 'son', 'con', 'para']
        if any(word in text_lower for word in spanish_words[:10]):
            return 'Spanish (likely)'
        
        # French common words
        french_words = ['le', 'de', 'et', 'à', 'un', 'il', 'être', 'et', 'en', 'avoir', 'que', 'pour', 'dans', 'ce', 'son', 'une', 'sur', 'avec', 'ne', 'se']
        if any(word in text_lower for word in french_words[:10]):
            return 'French (likely)'
            
    except Exception:
        pass
    
    return 'Unknown'

@app.get("/")
async def root():
    return {"message": "Hate Speech Detection API is running"}

@app.get("/health")
async def health_check():
    return {"status": "healthy"}

@app.post("/detect_language")
async def detect_language_endpoint(payload: TextIn):
    """Test endpoint for language detection"""
    try:
        text = payload.text
        if not text or not text.strip():
            return {'error': 'Empty text provided'}
        
        detected_language = detect_language(text)
        return {
            'input': text,
            'detected_language': detected_language,
            'text_length': len(text.strip())
        }
    except Exception as e:
        return {'error': f'Language detection failed: {str(e)}'}

@app.post('/analyze_text')
async def analyze_text(payload: TextIn):
    try:
        text = payload.text
        if not text or not text.strip():
            return {'error': 'Empty text provided'}
        
        lang = detect_language(text)
        res = classifier(text)[0]
        label = res.get('label')
        score = float(res.get('score', 0.0))
        
        # Convert LABEL_0/LABEL_1 to user-friendly labels
        prediction = "Hate Speech" if label == "LABEL_1" else "Not Hate Speech"
        
        return {
            'input': text, 
            'language': lang, 
            'prediction': prediction, 
            'confidence': score,
            'is_hate_speech': label == "LABEL_1"
        }
    except Exception as e:
        return {'error': f'Analysis failed: {str(e)}'}

@app.post('/analyze_audio')
async def analyze_audio(file: UploadFile = File(...)):
    temp_path = None
    try:
        if not file.filename:
            return {'error': 'No file provided'}
        
        # Check file extension for supported audio formats
        filename = file.filename.lower()
        if not (filename.endswith('.wav') or filename.endswith('.mp3') or filename.endswith('.m4a')):
            return {'error': 'Unsupported audio format. Please upload WAV, MP3, or M4A files.'}
        
        contents = await file.read()
        if len(contents) == 0:
            return {'error': 'Empty audio file.'}
        
        with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as temp_audio:
            temp_audio.write(contents)
            temp_path = temp_audio.name

        # Transcribe audio with error handling
        try:
            trans = whisper_model.transcribe(temp_path)
            text = trans.get('text', '').strip()
        except Exception as trans_err:
            return {'error': f'Audio transcription failed: {str(trans_err)}'}

        if not text:
            return {'error': 'No speech detected in audio.'}

        # Classify transcribed text
        lang = detect_language(text)
        res = classifier(text)[0]
        label = res.get('label')
        score = float(res.get('score', 0.0))
        
        # Convert LABEL_0/LABEL_1 to user-friendly labels
        prediction = "Hate Speech" if label == "LABEL_1" else "Not Hate Speech"

        return {
            'transcript': text, 
            'language': lang, 
            'prediction': prediction, 
            'confidence': score,
            'is_hate_speech': label == "LABEL_1"
        }
    
    except Exception as e:
        return {'error': f'Audio analysis failed: {str(e)}'}
    
    finally:
        # Clean up temp file
        if temp_path and os.path.exists(temp_path):
            os.remove(temp_path)
