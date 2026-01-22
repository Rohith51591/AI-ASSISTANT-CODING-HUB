
import random
import tkinter as tk
from tkinter import ttk
from tkinter import messagebox



products = {
    "DMart Premia Sugar": (229, 314),
    "DMart Premia Groundnut": (96, 127),
    "DMart Premia Badam (Almonds)": (985, 1281),
    "DMart Premia Poha Jada": (67, 87),
    "DMart Premia Chana Dal": (89, 120),
    "DMart Swaad Chana Dal": (87, 89),
    "Premia Badam (Almonds)": (393, 393),
    "Nutraj California Almonds": (389, 389),
    "Rajma White": (95, 95),
    "Moong Dal": (122, 122),
    "Tata Sampann Chana Dal": (48, 48),
    "Premia Regular Kaju": (460, 460),
    "Kalbavi Cashews": (399, 399),
    "Premia Dal Khichadi": (70, 70),
    "Premia Rice Red": (87, 87),
    "Premia Basmati Rice": (675, 675),
    "Premia Besan": (131, 131),
    "Premia Rava": (61, 61),
    "Premia Idli Rava": (69, 69),
    "Premia Sabudana": (51, 51),
    "Surf Excel Matic Liquid Detergent": (671, 971),
    "Star Bright Matic Liquid Detergent": (375, 655)
}
# Function to create the GUI for product  genrat the bill in the gui it self only 
def create_gui():
    root = tk.Tk()
    root.title("Retail Store Billing System")

    tk.Label(root, text="Customer Name:").grid(row=0, column=0)
    customer_name_entry = tk.Entry(root)
    customer_name_entry.grid(row=0, column=1)

    tk.Label(root, text="Customer Phone:").grid(row=1, column=0)
    customer_phone_entry = tk.Entry(root)
    customer_phone_entry.grid(row=1, column=1)

    tk.Label(root, text="Select Product:").grid(row=2, column=0)
    product_combobox = ttk.Combobox(root, values=list(products.keys()))
    product_combobox.grid(row=2, column=1)

    tk.Label(root, text="Quantity:").grid(row=3, column=0)
    quantity_entry = tk.Entry(root)
    quantity_entry.grid(row=3, column=1)

    cart = {}
    total_amount = 0

    def add_to_cart():
        nonlocal total_amount
        product = product_combobox.get()
        quantity = int(quantity_entry.get())
        if product in products:
            price = random.randint(products[product][0], products[product][1])
            cart[product] = (quantity, price)
            total_amount += quantity * price
            print(f"Added {quantity} x {product} to cart. Total amount: ₹{total_amount}")

    add_button = tk.Button(root, text="Add to Cart", command=add_to_cart)
    add_button.grid(row=4, column=0, columnspan=2)

    def generate_bill():
        print("\n--- Bill ---")
        print(f"Customer Name: {customer_name_entry.get()}")
        print(f"Customer Phone: {customer_phone_entry.get()}")
        for item, (qty, price) in cart.items():
            print(f"{item}: {qty} x ₹{price} = ₹{qty * price}")
        print(f"Total Amount: ₹{total_amount}")

    bill_button = tk.Button(root, text="Generate Bill", command=generate_bill)
    bill_button.grid(row=5, column=0, columnspan=2)

    root.mainloop()

create_gui()

# Function to generate bill
def generate_bill():
    customer_name = input("Enter customer name: ")
    customer_phone = input("Enter customer phone number: ")
    cart = {}
    total_amount = 0

    while True:
        product = input("Enter product name (or type 'done' to finish): ")
        if product.lower() == 'done':
            break
        if product in products:
            quantity = int(input(f"Enter quantity for {product}: "))
            price = random.randint(products[product][0], products[product][1])
            cart[product] = (quantity, price)
            total_amount += quantity * price
        else:
            print("Product not found. Please try again.")

    print("\n--- Bill ---")
    print(f"Customer Name: {customer_name}")
    print(f"Customer Phone: {customer_phone}")
    for item, (qty, price) in cart.items():
        print(f"{item}: {qty} x ₹{price} = ₹{qty * price}")
    print(f"Total Amount: ₹{total_amount}")

# Call the function to generate the bill
products = {
    "DMart Premia Sugar": (229, 314),
    "DMart Premia Groundnut": (96, 127),
    "DMart Premia Badam (Almonds)": (985, 1281),
    "DMart Premia Poha Jada": (67, 87),
    "DMart Premia Chana Dal": (89, 120),
    "DMart Swaad Chana Dal": (87, 89),
    "Premia Badam (Almonds)": (393, 393),
    "Nutraj California Almonds": (389, 389),
    "Rajma White": (95, 95),
    "Moong Dal": (122, 122),
    "Tata Sampann Chana Dal": (48, 48),
    "Premia Regular Kaju": (460, 460),
    "Kalbavi Cashews": (399, 399),
    "Premia Dal Khichadi": (70, 70),
    "Premia Rice Red": (87, 87),
    "Premia Basmati Rice": (675, 675),
    "Premia Besan": (131, 131),
    "Premia Rava": (61, 61),
    "Premia Idli Rava": (69, 69),
    "Premia Sabudana": (51, 51),
    "Surf Excel Matic Liquid Detergent": (671, 971),
    "Star Bright Matic Liquid Detergent": (375, 655)
}

def create_gui():
    root = tk.Tk()
    root.title("Retail Store Billing System")
    root.geometry("600x700")
    root.config(bg="#2c3e50")
    
    # Header
    header = tk.Label(root, text="🛍️ Retail Store Billing System", font=("Arial", 18, "bold"), 
                      bg="#e74c3c", fg="white", pady=10)
    header.grid(row=0, column=0, columnspan=2, sticky="ew")
    
    # Customer details frame
    frame1 = tk.Frame(root, bg="#34495e", padx=10, pady=10)
    frame1.grid(row=1, column=0, columnspan=2, sticky="ew", padx=10, pady=5)
    
    tk.Label(frame1, text="Customer Name:", font=("Arial", 10, "bold"), bg="#34495e", fg="#ecf0f1").pack(anchor="w")
    customer_name_entry = tk.Entry(frame1, font=("Arial", 10), width=40, bg="#ecf0f1")
    customer_name_entry.pack(fill="x", pady=5)
    
    tk.Label(frame1, text="Customer Phone:", font=("Arial", 10, "bold"), bg="#34495e", fg="#ecf0f1").pack(anchor="w")
    customer_phone_entry = tk.Entry(frame1, font=("Arial", 10), width=40, bg="#ecf0f1")
    customer_phone_entry.pack(fill="x", pady=5)
    
    # Product selection frame
    frame2 = tk.Frame(root, bg="#34495e", padx=10, pady=10)
    frame2.grid(row=2, column=0, columnspan=2, sticky="ew", padx=10, pady=5)
    
    tk.Label(frame2, text="Select Product:", font=("Arial", 10, "bold"), bg="#34495e", fg="#ecf0f1").pack(anchor="w")
    product_combobox = ttk.Combobox(frame2, values=list(products.keys()), font=("Arial", 10), width=38)
    product_combobox.pack(fill="x", pady=5)
    
    tk.Label(frame2, text="Quantity:", font=("Arial", 10, "bold"), bg="#34495e", fg="#ecf0f1").pack(anchor="w")
    quantity_entry = tk.Entry(frame2, font=("Arial", 10), width=40, bg="#ecf0f1")
    quantity_entry.pack(fill="x", pady=5)
    
    # Cart display
    tk.Label(root, text="Cart Items:", font=("Arial", 12, "bold"), bg="#2c3e50", fg="#f39c12").pack()
    
    cart_text = tk.Text(root, height=10, width=70, font=("Courier", 9), bg="#ecf0f1", fg="#2c3e50")
    cart_text.pack(padx=10, pady=5)
    
    cart = {}
    total_amount = [0]
    
    def add_to_cart():
        product = product_combobox.get()
        try:
            quantity = int(quantity_entry.get())
            if product in products:
                price = random.randint(products[product][0], products[product][1])
                cart[product] = (quantity, price)
                total_amount[0] += quantity * price
                update_cart_display()
                quantity_entry.delete(0, tk.END)
                product_combobox.set("")
            else:
                messagebox.showerror("Error", "Product not found!")
        except ValueError:
            messagebox.showerror("Error", "Enter valid quantity!")
    
    def update_cart_display():
        cart_text.delete(1.0, tk.END)
        cart_text.insert(tk.END, "Item | Quantity | Price | Total\n")
        cart_text.insert(tk.END, "-" * 50 + "\n")
        for item, (qty, price) in cart.items():
            cart_text.insert(tk.END, f"{item}\n{qty} x ₹{price} = ₹{qty * price}\n\n")
        cart_text.insert(tk.END, f"\n{'='*50}\nTotal: ₹{total_amount[0]}\n")
    
    def generate_bill():
        if not cart:
            messagebox.showwarning("Warning", "Cart is empty!")
            return
        bill = f"--- BILL ---\nCustomer: {customer_name_entry.get()}\nPhone: {customer_phone_entry.get()}\n\n"
        for item, (qty, price) in cart.items():
            bill += f"{item}: {qty} x ₹{price} = ₹{qty * price}\n"
        bill += f"\nTotal: ₹{total_amount[0]}"
        messagebox.showinfo("Bill", bill)
    
    # Buttons
    button_frame = tk.Frame(root, bg="#2c3e50")
    button_frame.pack(pady=10)
    
    add_btn = tk.Button(button_frame, text="Add to Cart", command=add_to_cart, bg="#27ae60", 
                        fg="white", font=("Arial", 10, "bold"), padx=15, pady=8)
    add_btn.pack(side="left", padx=5)
    
    bill_btn = tk.Button(button_frame, text="Generate Bill", command=generate_bill, bg="#3498db", 
                         fg="white", font=("Arial", 10, "bold"), padx=15, pady=8)
    bill_btn.pack(side="left", padx=5)
    
    root.mainloop()

create_gui()
