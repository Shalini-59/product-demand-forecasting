import tkinter as tk
from tkinter import messagebox
import pandas as pd
import matplotlib.pyplot as plt


# Function to calculate forecast
def forecast_demand():
    try:
        sales_data = entry.get()

        # Convert input string into list
        sales_list = list(map(int, sales_data.split(",")))

        df = pd.DataFrame(sales_list, columns=["Sales"])

        # Moving average (3 months)
        df["Moving Average"] = df["Sales"].rolling(window=3).mean()

        predicted_value = df["Moving Average"].iloc[-1]

        result_label.config(
            text=f"Predicted Demand (Next Month): {round(predicted_value,2)} units"
        )

        # Plot graph
        plt.plot(df["Sales"], marker="o", label="Actual Sales")
        plt.plot(df["Moving Average"], marker="o", label="Moving Average Forecast")
        plt.title("Demand Forecasting Graph")
        plt.xlabel("Months")
        plt.ylabel("Sales")
        plt.legend()
        plt.show()

    except:
        messagebox.showerror(
            "Invalid Input",
            "Enter values like: 120,130,150,160"
        )


# GUI window
root = tk.Tk()
root.title("Product Demand Forecasting System")
root.geometry("450x300")
root.config(bg="#e6f2ff")


title_label = tk.Label(
    root,
    text="Product Demand Forecasting",
    font=("Arial", 16, "bold"),
    bg="#e6f2ff"
)
title_label.pack(pady=15)


instruction_label = tk.Label(
    root,
    text="Enter monthly sales (comma separated):",
    font=("Arial", 12),
    bg="#e6f2ff"
)
instruction_label.pack()


entry = tk.Entry(root, width=35, font=("Arial", 12))
entry.pack(pady=10)


forecast_button = tk.Button(
    root,
    text="Predict Demand",
    command=forecast_demand,
    bg="#4CAF50",
    fg="white",
    font=("Arial", 12, "bold")
)
forecast_button.pack(pady=10)


result_label = tk.Label(
    root,
    text="",
    font=("Arial", 12, "bold"),
    bg="#e6f2ff"
)
result_label.pack(pady=15)


root.mainloop()