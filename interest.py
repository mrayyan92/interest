import tkinter as tk
from tkinter import messagebox

def calculate_interest():
    try:
        p = float(entry_principal.get())
        t = float(entry_time.get())
        r = float(entry_rate.get())

        si = (p * t * r) / 100
        ci = p * ((1 + r / 100) ** t) - p

        messagebox.showinfo("Result",
                            f"Simple Interest: {si:.2f}\nCompound Interest: {ci:.2f}")
    except ValueError:
        messagebox.showerror("Error", "Please enter valid numeric values.")

root = tk.Tk()
root.title("Simple & Compound Interest Calculator")
root.geometry("400x350")

label_principal = tk.Label(root, text="Principal Amount:", font=("Arial", 12))
label_principal.pack(pady=5)

entry_principal = tk.Entry(root, width=30)
entry_principal.pack(pady=5)

label_time = tk.Label(root, text="Time Period (years):", font=("Arial", 12))
label_time.pack(pady=5)

entry_time = tk.Entry(root, width=30)
entry_time.pack(pady=5)

label_rate = tk.Label(root, text="Rate of Interest (%):", font=("Arial", 12))
label_rate.pack(pady=5)

entry_rate = tk.Entry(root, width=30)
entry_rate.pack(pady=5)

btn = tk.Button(root, text="Calculate Interest", font=("Arial", 12), command=calculate_interest)
btn.pack(pady=20)

root.mainloop()