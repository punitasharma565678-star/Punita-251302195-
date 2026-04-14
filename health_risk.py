import tkinter as tk
from tkinter import messagebox

def calculate_risk():
    name = name_entry.get()
    age = age_entry.get()
    gender = gender_var.get()
    bp = bp_entry.get()
    sugar = sugar_entry.get()
    bmi = bmi_entry.get()
    smoking = smoking_var.get()
    exercise = exercise_var.get()

    if not all([name, age, bp, sugar, bmi]):
        messagebox.showwarning("Warning", "Sab fields fill karo!")
        return

    try:
        age = int(age)
        bp = int(bp)
        sugar = int(sugar)
        bmi = float(bmi)
    except:
        messagebox.showerror("Error", "Sahi values daalo!")
        return

    risk_score = 0

    if age > 50: risk_score += 2
    elif age > 35: risk_score += 1

    if bp > 140: risk_score += 3
    elif bp > 120: risk_score += 1

    if sugar > 200: risk_score += 3
    elif sugar > 140: risk_score += 2
    elif sugar > 100: risk_score += 1

    if bmi > 30: risk_score += 2
    elif bmi > 25: risk_score += 1

    if smoking == "Yes": risk_score += 3

    if exercise == "Never": risk_score += 2
    elif exercise == "Weekly": risk_score += 1

    if risk_score <= 3:
        risk = "🟢 LOW RISK"
        msg = "Aap healthy hain! Aise hi rehna!"
        color = "#2ecc71"
    elif risk_score <= 7:
        risk = "🟡 MEDIUM RISK"
        msg = "Thoda dhyan rakho — healthy lifestyle apnao!"
        color = "#f39c12"
    else:
        risk = "🔴 HIGH RISK"
        msg = "Please doctor se milo — turant!"
        color = "#e74c3c"

    result_label.config(
        text=f"Patient: {name}\nRisk Level: {risk}\n{msg}",
        fg=color
    )

root = tk.Tk()
root.title("🏥 Patient Health Risk Predictor")
root.geometry("450x600")
root.configure(bg="#1a1a2e")

tk.Label(root, text="🏥 Health Risk Predictor",
         font=("Courier New", 16, "bold"),
         bg="#1a1a2e", fg="#e94560").pack(pady=15)

frame = tk.Frame(root, bg="#16213e", padx=20, pady=20)
frame.pack(padx=20, fill="x")

def add_field(label, row):
    tk.Label(frame, text=label, bg="#16213e", fg="white",
             font=("Courier New", 10)).grid(row=row, column=0, sticky="w", pady=5)

add_field("Patient Name:", 0)
name_entry = tk.Entry(frame, bg="#0f3460", fg="white", font=("Courier New", 10))
name_entry.grid(row=0, column=1, pady=5, padx=10)

add_field("Age:", 1)
age_entry = tk.Entry(frame, bg="#0f3460", fg="white", font=("Courier New", 10))
age_entry.grid(row=1, column=1, pady=5, padx=10)

add_field("Gender:", 2)
gender_var = tk.StringVar(value="Male")
tk.OptionMenu(frame, gender_var, "Male", "Female").grid(row=2, column=1, pady=5, padx=10)

add_field("Blood Pressure:", 3)
bp_entry = tk.Entry(frame, bg="#0f3460", fg="white", font=("Courier New", 10))
bp_entry.grid(row=3, column=1, pady=5, padx=10)

add_field("Sugar Level (mg/dL):", 4)
sugar_entry = tk.Entry(frame, bg="#0f3460", fg="white", font=("Courier New", 10))
sugar_entry.grid(row=4, column=1, pady=5, padx=10)

add_field("BMI:", 5)
bmi_entry = tk.Entry(frame, bg="#0f3460", fg="white", font=("Courier New", 10))
bmi_entry.grid(row=5, column=1, pady=5, padx=10)

add_field("Smoking:", 6)
smoking_var = tk.StringVar(value="No")
tk.OptionMenu(frame, smoking_var, "Yes", "No").grid(row=6, column=1, pady=5, padx=10)

add_field("Exercise:", 7)
exercise_var = tk.StringVar(value="Weekly")
tk.OptionMenu(frame, exercise_var, "Daily", "Weekly", "Never").grid(row=7, column=1, pady=5, padx=10)

tk.Button(root, text="🔍 Check Health Risk",
          command=calculate_risk,
          bg="#e94560", fg="white",
          font=("Courier New", 12, "bold"),
          relief="flat").pack(pady=15, padx=20, fill="x")

result_label = tk.Label(root, text="",
                         font=("Courier New", 12, "bold"),
                         bg="#1a1a2e", fg="white",
                         wraplength=400)
result_label.pack(pady=10)

root.mainloop()