import tkinter as tk

first_number = None
operator = None
new_number = False

root = tk.Tk()
root.title("Professional Calculator")
root.geometry("420x620")
root.configure(bg="#1E1E1E")
root.resizable(False, False)

display = tk.Entry(
    root,
    font=("Segoe UI", 30),
    bg="#2B2B2B",
    fg="white",
    justify="right",
    relief="flat",
    bd=10
)
display.pack(fill="x", padx=20, pady=20, ipady=20)

def clear():
    global first_number, operator, new_number
    display.delete(0, tk.END)
    first_number = None
    operator = None
    new_number = False

def backspace():
    txt = display.get()
    display.delete(0, tk.END)
    display.insert(0, txt[:-1])

def number_click(num):
    global new_number
    if new_number:
        display.delete(0, tk.END)
        new_number = False
    display.insert(tk.END, num)

def operator_click(op):
    global first_number, operator, new_number
    try:
        first_number = float(display.get())
    except ValueError:
        return
    operator = op
    new_number = True

def calculate():
    global first_number, operator, new_number
    try:
        second = float(display.get())
    except ValueError:
        return

    if operator == "+":
        ans = first_number + second
    elif operator == "-":
        ans = first_number - second
    elif operator == "*":
        ans = first_number * second
    elif operator == "/":
        if second == 0:
            display.delete(0, tk.END)
            display.insert(0, "Error")
            return
        ans = first_number / second
    else:
        return

    display.delete(0, tk.END)
    if ans == int(ans):
        ans = int(ans)
    display.insert(0, str(ans))
    new_number = True

button_frame = tk.Frame(root, bg="#1E1E1E")
button_frame.pack(expand=True, fill="both", padx=15, pady=10)

buttons = [
    ["C","⌫","/","*"],
    ["7","8","9","-"],
    ["4","5","6","+"],
    ["1","2","3","="],
    ["0","."]
]

for r,row in enumerate(buttons):
    for c,text in enumerate(row):
        if text in ["+","-","*","/","="]:
            bg="#FF9500"
        elif text in ["C","⌫"]:
            bg="#505050"
        else:
            bg="#3A3A3A"

        cmd=None
        if text.isdigit():
            cmd=lambda t=text:number_click(t)
        elif text==".":
            cmd=lambda:number_click(".")
        elif text in ["+","-","*","/"]:
            cmd=lambda t=text:operator_click(t)
        elif text=="=":
            cmd=calculate
        elif text=="C":
            cmd=clear
        elif text=="⌫":
            cmd=backspace

        b=tk.Button(button_frame,text=text,font=("Segoe UI",18,"bold"),
                    bg=bg,fg="white",activebackground="#666666",
                    activeforeground="white",relief="flat",bd=0,
                    command=cmd)
        b.grid(row=r,column=c,padx=6,pady=6,sticky="nsew")

for i in range(len(buttons)):
    button_frame.rowconfigure(i,weight=1)
for i in range(4):
    button_frame.columnconfigure(i,weight=1)

root.mainloop()
