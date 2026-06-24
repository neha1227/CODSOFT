import tkinter as tk
from tkinter import messagebox
def calculate():
    try:
        num1=float(entry1.get())
        num2=float(entry2.get())
        op=operation.get()
        if op =="+":
            result=num1+num2
        elif op == "-":
            result=num1-num2
        elif op == "*":
            result=num1*num2
        elif op == "/":
            if num2 == 0:
                messagebox.showerror("Error","Division by zero is not alllowed!")
                return
            result=num1/num2
        else:
            messagebox.showerror("Error","Selected an operation!")
            return
        result_label.config(text=f"Result:{result}")
    except ValueError:
        messagebox.showerror("Error","Please enter valid numbers!")
def clear():
    entry1.delete(0,tk.END)
    entry2.delete(0,tk.END)
    result_label.config(text="Result: ")
root=tk.Tk()
root.title("Simple Calculator")
root.geometry("500x400")
tk.Label(root, text="First Number").pack(pady=5)
entry1 = tk.Entry(root)
entry1.pack()
tk.Label(root, text="Second Number").pack(pady=5)
entry2 = tk.Entry(root)
entry2.pack()

operation = tk.StringVar()

tk.Label(root, text="Select Operation").pack(pady=5)

tk.Radiobutton(root, text="Addition (+)", variable=operation, value="+").pack()
tk.Radiobutton(root, text="Subtraction (-)", variable=operation, value="-").pack()
tk.Radiobutton(root, text="Multiplication (*)", variable=operation, value="*").pack()
tk.Radiobutton(root, text="Division (/)", variable=operation, value="/").pack()

tk.Button(root, text="Calculate", command=calculate).pack(pady=10)
tk.Button(root, text="Clear", command=clear).pack(pady=5)

result_label = tk.Label(root, text="Result: ")
result_label.pack()

root.mainloop()



    
