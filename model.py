import pickle

model = pickle.load(open("model.pkl", "rb"))
vectorizer = pickle.load(open("vectorizer.pkl", "rb"))

def predict_message(message):
    message_vec = vectorizer.transform([message])
    result = model.predict(message_vec)[0]
    
    if result == 1:
        return "⚠️ Phishing Detected"
    else:
        return "✅ Safe Message" 