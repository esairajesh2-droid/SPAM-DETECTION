import joblib
from app import preprocess_text

model = joblib.load("artifacts/spam_classifier.pkl")

print(model)
print("Classes:", model.classes_)

msg = "WINNER!! You have won a free prize. Call now to claim 900 cash"
cleaned = preprocess_text(msg)

print("Cleaned text:", cleaned)
print("Raw message prediction    :", model.predict([msg]))
print("Cleaned message prediction:", model.predict([cleaned]))