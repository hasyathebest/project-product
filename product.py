from tkinter import *

root=Tk()

root.title("Getting started with widgets")
root.geometry("400x300")

note_label=tk.label(root,text="This apop calculates the product of 2 numbers")

label1=tk.Label(root,text="Enter first number")
label1.pack()
entry1=tk.Entry(root)
entry1.pack()

label2=tk.Label(root,text="Enter secod number")
label2.pack()
entry2=tk.Entry(root)
entry2.pack()

def calculate_product():
    try:
        num1 = float(entry1.get())
        num2 = float(entry2.get())
        product = num1 * num2
        result_text.delete(1.0, tk.END)
        result_text.insert(tk.END, F"The product is: {product}")\

calculate_button = tk.Button(root, text="Calculate Product", command=calculate_product)
calculate_button.pack()
result_text = tk.Text(root, height=3, width=40)
result_text.pack()

root.mainloop()