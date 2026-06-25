# RAG_project
# 🏥 Vihara Hospital AI Assistant

## 📌 Project Overview

Vihara Hospital AI Assistant is an AI-powered healthcare support system developed using Flask, HTML, CSS, and AI technologies. The application helps patients and hospital staff access information from different hospital departments through an interactive web interface.

The system provides quick responses to user queries related to doctors, appointments, billing, insurance, laboratory services, emergency support, medical information, FAQs, and hospital policies.

---

## 🚀 Features

### ✅ Department Selection

Users can select any hospital department:

* 👨‍⚕️ Doctors
* 📅 Appointments
* 💳 Billing
* 📑 Insurance
* 🏢 Reception
* 💊 Medical
* 🚑 Emergency
* 🧪 Laboratory
* ❓ FAQ
* 📋 Policies

### ✅ AI-Powered Responses

* Intelligent question answering
* Department-wise information retrieval
* Fast and accurate responses

### ✅ User-Friendly Interface

* Modern responsive design
* Mobile-friendly layout
* Interactive department cards
* Clean hospital dashboard

### ✅ Hospital Statistics Dashboard

Displays:

* 24x7 Emergency Service
* 10 Departments
* 500+ Daily Patients
* AI Smart Support

---

## 🛠️ Technologies Used

### Frontend

* HTML5
* CSS3
* JavaScript

### Backend

* Python
* Flask

### AI & RAG Components

* LangChain
* Ollama
* ChromaDB
* Embedding Models
* Large Language Models (LLMs)

---

## 📂 Project Structure

```text
Vihara-Hospital-AI/
│
├── app.py
├── templates/
│   └── index.html
│
├── static/
│   ├── css/
│   └── images/
│
├── departments/
│   ├── doctors.txt
│   ├── appointments.txt
│   ├── billing.txt
│   ├── insurance.txt
│   └── ...
│
├── chroma_db/
│
├── requirements.txt
│
└── README.md
```

## ⚙️ Installation

### Step 1: Clone Project

```bash
git clone https://github.com/your-repository/vihara-hospital-ai.git
```

### Step 2: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 3: Start Ollama

```bash
ollama serve
```

### Step 4: Pull Required Models

```bash
ollama pull llama3.1
ollama pull nomic-embed-text-v2-moe
```

### Step 5: Run Application

```bash
python app.py
```

### Step 6: Open Browser

```text
http://127.0.0.1:5000
```

---

## 🎯 Workflow

1. User selects a department.
2. User enters a question.
3. Flask receives the request.
4. AI model processes the query.
5. Relevant department data is retrieved using RAG.
6. AI generates a response.
7. Answer is displayed on the web page.

---

## 🔒 Benefits

* Faster patient support
* Reduced staff workload
* 24/7 availability
* Accurate information retrieval
* Easy department navigation

---

## 👨‍💻 Developed By

Project Name: Vihara Hospital AI Assistant

Technology Stack:
Flask + LangChain + Ollama + ChromaDB + HTML/CSS

Purpose:
To provide intelligent hospital information support using Artificial Intelligence and Retrieval Augmented Generation (RAG).
