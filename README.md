# 🏥 MediBook AI - Voice-Enabled Healthcare Portal

MediBook AI is a next-generation healthcare management platform that integrates **Voice AI** to streamline the booking and management process. It allows patients to book appointments using voice commands and provides doctors with an AI-assisted dashboard for patient history.

## 🚀 Features

* **🗣️ Voice-Activated Booking**: Patients can say "Book an appointment with Dr. Smith for Tuesday" to schedule visits.
* **Real-time Scheduling**: Dynamic calendar availability checking.
* **Doctor Dashboard**: View patient history, prescriptions, and upcoming slots.
* **Secure Records**: Encrypted storage for sensitive medical data.
* **Interactive UI**: Modern, responsive interface built with React.

## 🛠️ Tech Stack

* **Frontend**: React.js, Tailwind CSS, Vite
* **Backend**: FastAPI (Python), Uvicorn
* **Database**: MySQL
* **AI & NLP**: Python SpeechRecognition, NLTK/Spacy (for intent recognition)
* **Deployment**: Docker (Optional)

## ⚙️ Installation

### Backend (FastAPI)
1.  Navigate to the backend folder:
    ```bash
    cd backend
    pip install -r requirements.txt
    ```
2.  Start the server:
    ```bash
    uvicorn main:app --reload
    ```

### Frontend (React)
1.  Navigate to the frontend folder:
    ```bash
    cd frontend
    npm install
    ```
2.  Start the UI:
    ```bash
    npm run dev
    ```

## 🔮 Future Improvements
* Integration with wearable devices for real-time health monitoring.
* AI Chatbot for preliminary symptom checking.
