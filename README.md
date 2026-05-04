# 💸 Personal Expense Tracker with Data Visualization

A professional Python-based financial analytics tool designed to track, categorize, and visualize personal spending. 

## 🚀 Overview
This project solves the problem of "invisible spending" by providing a structured dashboard to monitor daily expenses. It features a modular backend and a Streamlit frontend.

## ✨ Key Features
*   **Data Ingestion**: Manual entry and CSV file support.
*   **Persistent Storage**: Uses SQLite to store transaction history locally.
*   **Automated Visualization**: Generates real-time bar charts for category-wise spending.
*   **Financial Insights**: Calculates total monthly spending and savings trends.

## 🛠️ Tech Stack
*   **Language**: Python 3.11
*   **Library**: Pandas (Analysis), Matplotlib (Charts), Streamlit (Dashboard)
*   **Database**: SQLite

## 🏗️ Project Structure
- `main.py`: The core application script.
- `requirements.txt`: Project dependencies.
- `.gitignore`: Files excluded from GitHub (like the database and venv)[cite: 1].

## 🚦 How to Run
1. Install dependencies: `pip install -r requirements.txt`[cite: 1]
2. Run the dashboard: `streamlit run main.py`[cite: 1]