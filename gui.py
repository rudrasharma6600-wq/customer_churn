import tkinter as tk
from tkinter import messagebox

def predict():
    gender = gender_var.get()
    contract = contract_var.get()
    tenure = int(tenure_entry.get())
    monthly = float(monthly_entry.get())

    if contract == "Month-to-month" and tenure < 12 and monthly > 70:
        result.config(text="⚠ Customer Will Leave", fg="red")
    else:
        result.config(text="✅ Customer Will Stay", fg="green")

root = tk.Tk()
root.title("Customer Churn Prediction")
root.geometry("500x500")
root.configure(bg="#EAF6FF")

title = tk.Label(root,
                 text="Customer Churn Prediction",
                 font=("Arial",20,"bold"),
                 bg="#EAF6FF")
title.pack(pady=15)

gender_var = tk.StringVar(value="Male")
contract_var = tk.StringVar(value="Month-to-month")

tk.Label(root,text="Gender",bg="#EAF6FF").pack()
tk.OptionMenu(root,gender_var,"Male","Female").pack()

tk.Label(root,text="Contract",bg="#EAF6FF").pack()
tk.OptionMenu(root,contract_var,
              "Month-to-month",
              "One year",
              "Two year").pack()

tk.Label(root,text="Tenure (Months)",bg="#EAF6FF").pack()
tenure_entry=tk.Entry(root)
tenure_entry.pack()

tk.Label(root,text="Monthly Charges",bg="#EAF6FF").pack()
monthly_entry=tk.Entry(root)
monthly_entry.pack()

tk.Button(root,
          text="Predict",
          bg="green",
          fg="white",
          command=predict).pack(pady=15)

result=tk.Label(root,
                text="",
                font=("Arial",16,"bold"),
                bg="#EAF6FF")
result.pack(pady=20)

root.mainloop()
echo "# spam-email-claasifier" >> README.md
git init
git add README.md
git commit -m "first commit"
git branch -M main
git remote add origin https://github.com/rudrasharma6600-wq/spam-email-claasifier.git
git push -u origin main