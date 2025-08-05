Uber Trip Purpose & Fare Prediction System
A machine learning-powered desktop application that predicts trip purpose and fare (in INR) for Uber rides using trip data.

✨ Features
Predicts trip purpose such as Meeting, Customer Visit, Errand/Supplies.

Estimates fare in Indian Rupees (₹) using a regression model.

Tkinter-based GUI for interactive, real-time predictions.

Encodes categorical features like weekday, category, and route.

Automated feature engineering:

Extracted hour, weekday, and weekend flag from trip datetime

Generated route encodings (Start → Stop)

Modeling:

RandomForestClassifier → Trip Purpose Prediction

RandomForestRegressor → Fare Estimation

Performance:

Trip Purpose Accuracy: ~43% (multi-class)

Fare Prediction R²: ~0.99

🛠️ Tech Stack
Python: pandas, numpy, scikit-learn, joblib

GUI: Tkinter

Visualization: matplotlib (feature importance)

ML Models: Random Forest (Classification & Regression)

📷 Sample GUI
<img width="402" height="368" alt="Screenshot 2025-08-05 184000" src="https://github.com/user-attachments/assets/f787a04e-7f82-4fae-9b37-b0bf6935ea5c" />


🚀 How to Run
Clone the repository

Install dependencies:

pip install pandas numpy scikit-learn joblib matplotlib

Run the Tkinter app:

python uber_predictor_gui.py

Enter trip details and get purpose + fare predictions instantly!

