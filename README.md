# 🔐 AI Phishing Detection System

## 📌 Overview
The AI Phishing Detection System is a machine learning-based web application that detects whether a given message is **phishing (malicious)** or **safe (legitimate)**.  
It uses Natural Language Processing (NLP) techniques to analyze text and classify it in real-time.

---

## 🚀 Features
- Detects phishing messages using AI
- Simple and user-friendly web interface
- Real-time prediction
- Built using Machine Learning and NLP
- Easy to run and deploy

---

## 🧠 Technologies Used
- Python
- Scikit-learn
- Pandas
- Flask (Web Framework)
- HTML & CSS (Frontend)

---

## 📁 Project Structure
phishing-detector/
│
├── dataset.csv # Training dataset
├── train.py # Model training script
├── model.py # Prediction logic
├── app.py # Flask web app
├── model.pkl # Trained ML model
├── vectorizer.pkl # Text vectorizer
│
├── templates/
│ └── index.html # Frontend UI
│
└── README.md


---

## ⚙️ Installation & Setup

### 1. Clone the repository

git clone https://github.com/your-username/phishing-detector.git

cd phishing-detector


### 2. Install dependencies

pip install pandas scikit-learn flask


### 3. Train the model

python train.py


### 4. Run the application

python app.py


### 5. Open in browser

http://127.0.0.1:5000/


---

## 🧪 Example Inputs

### 🔴 Phishing Messages
- "Your bank account is blocked, click here"
- "You won a prize! Claim now"
- "Update your password immediately"

### 🟢 Safe Messages
- "Let's meet tomorrow"
- "Call me when you are free"
- "Project deadline is next week"

---

## 🎯 How It Works
1. The dataset is used to train a machine learning model.
2. Text is converted into numerical form using TF-IDF.
3. The model learns patterns of phishing vs safe messages.
4. User input is analyzed and classified in real-time.

---

## 🔮 Future Improvements
- Add URL detection
- Email phishing analysis
- Deep learning models (LSTM)
- Deploy on cloud (Render / Railway)
- Add confidence score

---

## 👨‍💻 Author
Jemini Verma

---

## 📌 Conclusion
This project demonstrates how AI and cybersecurity can be combined to detect phishing attacks and improve online safety.
