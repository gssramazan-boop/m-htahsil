import tkinter as tk

# Function to calculate gross amount from net amount

def calculate_gross(net_amount, tax_rate=0.18):
    gross_amount = net_amount / (1 - tax_rate)
    return gross_amount

# Function to show result in GUI

def show_result():
    net_amount = float(entry_net.get())
    gross_amount = calculate_gross(net_amount)
    label_result.config(text=f'Gross Amount: {gross_amount:.2f}')

# Create the main window
root = tk.Tk()
root.title('Net to Gross Calculator')

# Create input field for net amount
label_net = tk.Label(root, text='Enter Net Amount:')
label_net.pack()
entry_net = tk.Entry(root)
entry_net.pack()

# Create button to calculate
button_calculate = tk.Button(root, text='Calculate', command=show_result)
button_calculate.pack()

# Create label to show result
label_result = tk.Label(root, text='Gross Amount:')
label_result.pack()

# Start the main loop
root.mainloop()