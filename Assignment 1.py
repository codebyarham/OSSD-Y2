import tkinter as tk
from tkinter import ttk, messagebox

root = tk.Tk()
root.title("My App")
root.geometry("340x700")
root.resizable(False, False)

main_lbl = tk.Label(root, text="Number 1")
main_lbl.pack()
num1 = tk.Entry(root)
num1.pack()
main_lbl2 = tk.Label(root, text="Number 2")
main_lbl2.pack()
num2 = tk.Entry(root)
num2.pack()

op_lbl = tk.Label(root, text="Operation")
op_lbl.pack()
op_box = ttk.Combobox(root, values=["Add", "Subtract", "Multiply", "Divide"], state="readonly")
op_box.current(0)
op_box.pack()

def click():
    try:
        v1 = float(num1.get())
        v2 = float(num2.get())
    except ValueError:
        messagebox.showerror("Error", "please enter numbers only")
        return
    op = op_box.get()
    if op == "Add":
        r = v1 + v2
    elif op == "Subtract":
        r = v1 - v2
    elif op == "Multiply":
        r = v1 * v2
    else:
        if v2 == 0:
            messagebox.showerror("Error", "cant divide by zero")
            return
        r = v1 / v2
    if round_var.get() == "yes":
        r = round(r, 2)
    res.config(text="Result=" + str(r))
    history_box.insert(tk.END, f"{v1} {op} {v2} = {r}")
    bar["value"] = 100

calc_btn = tk.Button(root, text="Calculate", command=click, bg="lightblue")
calc_btn.pack(pady=5)

res = tk.Label(root, text="Result")
res.pack()

#spinbox:
pick_lbl = tk.Label(root, text="quick pick")
pick_lbl.pack()
num_spin = tk.Spinbox(root, from_=1, to=100, width=8)
num_spin.pack()
def fill_num():
    num2.delete(0, tk.END)
    num2.insert(0, num_spin.get())
fill_btn = tk.Button(root, text="put in Number 2", command=fill_num)
fill_btn.pack()

#slider:
def font_size(val):
    res.config(font=("Arial", int(float(val))))
size_scale = tk.Scale(root, from_=8, to=22, orient="horizontal", command=font_size)
size_scale.set(10)
size_scale.pack(fill="x")

#checkbox:
check_var = tk.BooleanVar()
check_chk = tk.Checkbutton(root, text="i checked the numbers", variable=check_var)
check_chk.pack()

#radiobuttons:
round_var = tk.StringVar(value="no")
round_lbl = tk.Label(root, text="round the result?")
round_lbl.pack()
tk.Radiobutton(root, text="yes", variable=round_var, value="yes").pack()
tk.Radiobutton(root, text="no", variable=round_var, value="no").pack()

#history:
hist_lbl = tk.Label(root, text="History")
hist_lbl.pack()
history_box = tk.Listbox(root, height=4)
history_box.pack(fill="x", padx=15)

#notes:
note_txt = tk.Text(root, height=3, width=32)
note_txt.pack(pady=5)
note_txt.insert("1.0", "write notes here...")

bar = ttk.Progressbar(root, length=150, mode="determinate")
bar.pack(pady=3)

def clear_all():
    num1.delete(0, tk.END)
    num2.delete(0, tk.END)
    res.config(text="Result", font=("Arial", 10))
    history_box.delete(0, tk.END)
    bar["value"] = 0
    note_txt.delete("1.0", tk.END)

clear_btn = tk.Button(root, text="Clear", command=clear_all)
clear_btn.pack(pady=3)

#menubar:
menubar = tk.Menu(root)
filemenu = tk.Menu(menubar, tearoff=0)
filemenu.add_command(label="Clear", command=clear_all)
filemenu.add_command(label="About", command=lambda: messagebox.showinfo("About", "my calculator app"))
filemenu.add_separator()
filemenu.add_command(label="Exit", command=root.destroy)
menubar.add_cascade(label="File", menu=filemenu)
root.config(menu=menubar)

root.mainloop()