from transformers import pipeline
import spacy

# Load models
summarizer = pipeline("summarization", model="facebook/bart-large-cnn", clean_up_tokenization_spaces=True)
nlp = spacy.load("en_core_web_sm")

def extract_themes(text):
    doc = nlp(text)
    return [chunk.text for chunk in doc.noun_chunks if len(chunk.text) > 2][:5]

def detect_sentiment(text):
    positive = ['like', 'love', 'good', 'great', 'want', 'need', 'improve', 'happy', 'satisfied']
    negative = ['bad', 'hate', 'poor', 'worst', 'no', 'not', 'don\'t']
    score = sum([text.lower().count(w) for w in positive]) - sum([text.lower().count(w) for w in negative])
    return "positive" if score >= 0 else "negative"

def summarize_response(text):
    if len(text.split()) < 10:
        return text
    try:
        # Set max_length to half of text length (but at least 20)
        max_len = max(20, len(text.split()) // 2)
        summary = summarizer(text, max_length=max_len, min_length=10, do_sample=False)
        return summary[0]['summary_text']
    except Exception as e:
        return text[:100] + "..."