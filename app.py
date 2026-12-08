from fastapi import FastAPI, Request, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel
import joblib
import re
import nltk
import os

from nltk.corpus import stopwords
from nltk.stem import PorterStemmer
from nltk.tokenize import word_tokenize


# ---------------- APPLICATION SETUP ----------------

app = FastAPI(
    title="SMS Spam Classifier",
    description="SMS Spam Detection using NLP and Machine Learning",
    version="1.0"
)


# ---------------- DIRECTORY CONFIGURATION ----------------

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


# ---------------- STATIC FILES ----------------

app.mount(
    "/static",
    StaticFiles(directory=os.path.join(BASE_DIR, "static")),
    name="static"
)


# ---------------- HTML TEMPLATES ----------------

templates = Jinja2Templates(
    directory=os.path.join(BASE_DIR, "templates")
)


# ---------------- LOAD MODEL ----------------
# Pipeline from the notebook: TfidfVectorizer + LinearSVC
# Labels in the notebook: 'ham' and 'spam'

model_path = os.path.join(BASE_DIR, "artifacts", "spam_classifier.pkl")

model = joblib.load(model_path)


# ---------------- NLP SETUP ----------------

nltk.download("punkt", quiet=True)
nltk.download("punkt_tab", quiet=True)
nltk.download("stopwords", quiet=True)

stemmer = PorterStemmer()

stop_words = set(stopwords.words("english"))


# ---------------- REQUEST SCHEMA ----------------

class SMSRequest(BaseModel):
    message: str


# ---------------- TEXT PREPROCESSING ----------------
# Same steps and order as the notebook:
# lowercase -> remove punctuation -> tokenize -> stopwords -> stemming -> join

def preprocess_text(text):

    # 1) Lowercase
    text = text.lower()

    # 2) Remove punctuation
    text = re.sub(r'[^\w\s]', '', text)

    # 3) Tokenization
    tokens = word_tokenize(text)

    # 4) Stopword removal
    tokens = [word for word in tokens if word not in stop_words]

    # 5) Stemming
    tokens = [stemmer.stem(word) for word in tokens]

    # 6) Join tokens back into one string
    return " ".join(tokens)


# ---------------- HOME PAGE ----------------

@app.get("/")
def home(request: Request):

    return templates.TemplateResponse(request, "index.html")


# ---------------- PREDICTION API ----------------

@app.post("/predict")
def predict_sms(data: SMSRequest):

    message = data.message

    # Empty message check (returns a proper 400 error)
    if not message.strip():
        raise HTTPException(
            status_code=400,
            detail="Please enter a valid SMS message."
        )

    cleaned_message = preprocess_text(message)

    # Pipeline takes the cleaned text and does TF-IDF internally
    prediction = model.predict([cleaned_message])[0]

    # Decision score: above 0 leans spam, below 0 leans ham
    score = float(model.decision_function([cleaned_message])[0])

    is_spam = str(prediction).lower() == "spam"

    return {
        "original_message": message,
        "is_spam": is_spam,
        "prediction": "SPAM" if is_spam else "HAM",
        "result": "Spam Message" if is_spam else "Ham Message",
        "score": round(score, 3)
    }