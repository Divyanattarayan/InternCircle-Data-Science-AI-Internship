# Project 05 – Streamlit Interactive Machine Learning Web App

## 🚀 Project Overview

This project focuses on deploying a trained Machine Learning model into an interactive web application using Streamlit.

The application uses a Decision Tree Classifier to predict whether a Titanic passenger would survive based on passenger details such as passenger class, gender, age, and ticket fare.

Users can enter passenger information and receive real-time survival predictions through a simple and user-friendly interface.

## 🌐 Live Demo

**Try the application here:**

[🚢 Titanic Survival Prediction – Live App](https://interncircle-data-science-ai-internship-dmwol9zxcnordltnhhdwuf.streamlit.app/)

## 🎯 Project Objectives

- Build an interactive web application using Streamlit.
- Load a trained Machine Learning model using Joblib.
- Accept user inputs through interactive widgets.
- Generate real-time predictions.
- Display prediction results and probabilities.

## 🛠️ Technologies Used

- Python
- Streamlit
- Pandas
- Scikit-learn
- Joblib
- Google Colab
- GitHub

## 🤖 Machine Learning Model

**Algorithm:** Decision Tree Classifier

**Learning Type:** Supervised Machine Learning

**Problem Type:** Binary Classification

**Dataset:** Titanic Dataset

### Input Features

1. Passenger Class (Pclass)
2. Gender (Sex)
3. Age
4. Ticket Fare (Fare)

### Prediction Output

- Passenger Survived
- Passenger Did Not Survive

The application also displays the predicted survival and non-survival probabilities.

## ✨ Application Features

- Interactive passenger details input.
- Passenger class selection.
- Gender selection.
- Age slider.
- Ticket fare slider.
- Real-time survival prediction.
- Prediction probability display.
- Simple and user-friendly interface.

## 📂 Project Structure

```text
Project-05-Interactive-ML-Web-App/
│
├── app.py
├── model.joblib
├── requirements.txt
└── README.md
```

## ⚙️ How to Run the Project Locally

### 1. Clone the Repository

```bash
git clone https://github.com/Divyanattarayan/InternCircle-Data-Science-AI-Internship.git
```

### 2. Navigate to the Project Folder

```bash
cd InternCircle-Data-Science-AI-Internship/Project-05-Interactive-ML-Web-App
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Application

```bash
streamlit run app.py
```

The application will open in your web browser.

## 📚 Learning Outcomes

Through this project, I learned:

- How to deploy a trained Machine Learning model.
- How to load saved models using Joblib.
- How to build interactive interfaces using Streamlit.
- How to connect user inputs with a Machine Learning model.
- How to display real-time predictions.
- How to deploy applications using Streamlit Community Cloud.

## 📌 Project Status

**Completed ✅**

Developed as part of the InternCircle Data Science & AI Internship.

---

**Developed by:** Divya R  
**Domain:** Data Science & Artificial Intelligence
