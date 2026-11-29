# 🏠 Housing Price Prediction System (Linear Regression)

A full-stack web dashboard built with **Python**, **Streamlit**, and **MySQL** designed to predict residential property prices using a **Linear Regression** machine learning algorithm.

## 📌 Project Overview

This repository tracks the end-to-end development of an interactive Housing Price Prediction System—starting from secure user authentication and database integration up to real-time machine learning price forecasting.

### 🚀 Development Roadmap (Current Stage to Finalization)

- **Stage 1: UI Design & MySQL User Authentication *(Completed)***
  - Built a responsive Streamlit web interface featuring a custom Sage Green navigation sidebar and header layout.
  - Integrated **MySQL** (`housing_prediction_db`) for user registration (**Sign Up**) and credential verification (**Login**) using modular Python functions.
  - Structured multi-page dashboard navigation (`Dashboard Overview`, `Dataset Preview`, and `Price Prediction`).

- **Stage 2: Kaggle Dataset Integration & Exploratory Analysis *(Upcoming)***
  - Import and clean the **Kaggle Housing Price Dataset** inside the `Dataset Preview` module.
  - Display dataset summaries, feature correlations, and visual price distributions.

- **Stage 3: Linear Regression Model Training & Final Deployment *(Final Stage)***
  - Train and evaluate a **Linear Regression** model using `scikit-learn` on key property features (area, bedrooms, bathrooms, stories, etc.).
  - Connect the trained model to the `Price Prediction` interface to generate instant, real-time house price estimates for authenticated users.

---

## 🛠️ Tech Stack

- **Frontend / UI:** Streamlit (Python)
- **Database:** MySQL 
- **Machine Learning (Final Stage):** Pandas, NumPy, Scikit-Learn (Linear Regression)

---

## ⚙️ Quick Setup

1. **Database Setup:** Run `database.sql` in MySQL phpMyAdmin to create `housing_prediction_db` and the `users` table.
2. **Install Dependencies:**
   ```bash
   pip install streamlit mysql-connector-python
3. **Run Application:**
   streamlit run app.py

