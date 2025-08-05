import tkinter as tk
from tkinter import messagebox
import joblib
import numpy as np

# Load saved models & encoders
purpose_model = joblib.load("purpose_model.pkl")
fare_model = joblib.load("fare_model.pkl")
le_purpose = joblib.load("le_purpose.pkl")
le_category = joblib.load("le_category.pkl")
le_start = joblib.load("le_start.pkl")
le_stop = joblib.load("le_stop.pkl")

# Weekday mapping
weekdays = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']

def predict_trip():
    try:
        # Read inputs
        miles = float(entry_miles.get())
        duration = float(entry_duration.get())
        category = entry_category.get()
        weekday = entry_weekday.get()
        start = entry_start.get()
        stop = entry_stop.get()
        hour = int(entry_hour.get())

        # Validate weekday
        if weekday not in weekdays:
            messagebox.showerror("Error", f"Invalid weekday! Choose from: {', '.join(weekdays)}")
            return

        weekend = 1 if weekday in ['Saturday', 'Sunday'] else 0

        # Prepare input for purpose prediction
        X_purpose = np.array([[miles, duration, hour,
                               le_category.transform([category])[0],
                               weekdays.index(weekday),
                               0]])  # route_enc dummy for now

        # Prepare input for fare prediction
        X_fare = np.array([[miles, duration, hour, weekend,
                            le_start.transform([start])[0],
                            le_stop.transform([stop])[0]]])

        # Predict
        purpose_idx = int(purpose_model.predict(X_purpose)[0])
        purpose = le_purpose.inverse_transform([purpose_idx])[0]
        fare_inr = fare_model.predict(X_fare)[0]

        messagebox.showinfo("Prediction", f"Predicted Purpose: {purpose}\nPredicted Fare: ₹{fare_inr:.2f}")

    except Exception as e:
        messagebox.showerror("Error", f"Prediction failed: {e}")

# Tkinter GUI
root = tk.Tk()
root.title("Uber Trip Predictor (Purpose + INR Fare)")

labels = ["Miles:", "Duration (min):", "Category (Business/Personal):",
          "Weekday (Monday...Sunday):", "Start Location:", "Stop Location:", "Hour of Trip (0-23):"]
entries = []

for i, lbl in enumerate(labels):
    tk.Label(root, text=lbl).grid(row=i, column=0, padx=5, pady=5, sticky='w')
    ent = tk.Entry(root)
    ent.grid(row=i, column=1, padx=5, pady=5)
    entries.append(ent)

entry_miles, entry_duration, entry_category, entry_weekday, entry_start, entry_stop, entry_hour = entries

tk.Button(root, text="Predict Trip", command=predict_trip).grid(row=len(labels), column=0, columnspan=2, pady=10)

root.mainloop()
