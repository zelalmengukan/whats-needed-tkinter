from tkinter import *
from tkinter import messagebox
from datetime import datetime

data = {}

home_window = Tk()
home_window.geometry("500x500")
home_window.resizable(False, False)
home_window.title("What's Needed?")
home_window.configure(bg="#483C32")

Label(home_window, text="Please Select a Category:", fg="#f5deb3", bg="#483C32",
      font=("arial", 18, "bold")).place(x=100, y=50)

category_listbox = Listbox(home_window, height=6, width=40)
category_listbox.place(x=120, y=100)

categories = ["Fruits/Vegetables", "Cleaning", "Frozen Food", "Food", "Take Notes"]
for i in range(len(categories)):
    category_listbox.insert(i, categories[i])


def check_category():
    selection = category_listbox.curselection()
    if not selection:
        messagebox.showwarning("Warning", "Please select a category first!")
        return None
    return categories[selection[0]]


def add_product():
    selected_category = check_category()
    if selected_category is None:
        return

    new_window = Toplevel()
    new_window.geometry("600x650")
    new_window.title(f"Save Product  {selected_category}")
    new_window.configure(bg="#483C32")

    Label(new_window, text=f"Category: {selected_category}", fg="#f5deb3", bg="#483C32",
          font=("arial", 14, "bold")).place(x=20, y=20)

    Label(new_window, text="Product Name:", fg="#f5deb3", bg="#483C32",
          font=("arial", 14, "bold")).place(x=20, y=60)
    name_entry = Entry(new_window, width=30)
    name_entry.place(x=180, y=65)

    Label(new_window, text="Expiration Date (DD.MM.YYYY):", fg="#f5deb3", bg="#483C32",
          font=("arial", 14, "bold")).place(x=20, y=100)
    date_entry = Entry(new_window, width=30)
    date_entry.place(x=180, y=130)

    filter_var = StringVar(value="all")  

    Label(new_window, text="Filter:", fg="#f5deb3", bg="#483C32",
          font=("arial", 12, "bold")).place(x=20, y=200)

    visible_indices = []

    def update_list():
        visible_indices.clear()
        product_listbox.delete(0, END)
        products = data.get(selected_category, [])
        today = datetime.now()
        selected_filter = filter_var.get()

        for idx, product in enumerate(products):
            name = product["name"]
            exp_str = product["exp"]
            days_left = None

            try:
                exp_date = datetime.strptime(exp_str, "%d.%m.%Y")
                days_left = (exp_date - today).days + 1  # Full day calculation

                if days_left < 0:
                    status = "EXPIRED ❌"
                    status_category = "expired"
                elif days_left <= 3:
                    status = f"LAST {days_left} DAYS ⚠️"
                    status_category = "critical"
                else:
                    status = f"{days_left} days left ✅"
                    status_category = "valid"
            except ValueError:
                status = "Invalid date"
                status_category = "invalid"

            if selected_filter == "all":
                pass
            elif selected_filter == "expired" and status_category != "expired":
                continue
            elif selected_filter == "critical" and status_category != "critical":
                continue
            elif selected_filter == "valid" and status_category != "valid":
                continue

            product_listbox.insert(END, f"{name}  -  EXP: {exp_str}  -  {status}")
            visible_indices.append(idx)

    
    radiobutton_all = Radiobutton(new_window, text="All", variable=filter_var, value="all",
                          command=update_list, bg="#483C32", fg="#f5deb3",
                          selectcolor="#483C32", activebackground="#483C32", activeforeground="#f5deb3")
    radiobutton_all.place(x=100, y=200)

    radiobutton_expired = Radiobutton(new_window, text="Expired", variable=filter_var, value="expired",
                            command=update_list, bg="#483C32", fg="#f5deb3",
                            selectcolor="#483C32", activebackground="#483C32", activeforeground="#f5deb3")
    radiobutton_expired.place(x=170, y=200)

    radiobutton_critical = Radiobutton(new_window, text="Last 3 Days", variable=filter_var, value="critical",
                            command=update_list, bg="#483C32", fg="#f5deb3",
                            selectcolor="#483C32", activebackground="#483C32", activeforeground="#f5deb3")
    radiobutton_critical.place(x=260, y=200)

    radiobutton_valid = Radiobutton(new_window, text="Valid", variable=filter_var, value="valid",
                            command=update_list, bg="#483C32", fg="#f5deb3",
                            selectcolor="#483C32", activebackground="#483C32", activeforeground="#f5deb3")
    radiobutton_valid.place(x=370, y=200)

    
    product_listbox = Listbox(new_window, width=70, height=15)
    product_listbox.place(x=20, y=240)

    def save_product():
        name = name_entry.get().strip()
        date_val = date_entry.get().strip()

        if not name or not date_val:
            messagebox.showwarning("Warning", "Please enter both product name and date!")
            return

        try:
            datetime.strptime(date_val, "%d.%m.%Y")
        except ValueError:
            messagebox.showerror("Error", "Enter date in DD.MM.YYYY format. E.g.: 25.12.2026")
            return

        if selected_category not in data:
            data[selected_category] = []

        data[selected_category].append({"name": name, "exp": date_val})

        name_entry.delete(0, END)
        date_entry.delete(0, END)
        update_list()

    def delete_product():
        selection = product_listbox.curselection()
        if not selection:
            messagebox.showwarning("Warning", "Select a product from the list to delete!")
            return

        
        list_index = selection[0]
        actual_index = visible_indices[list_index]

        del data[selected_category][actual_index]
        update_list()

    Button(new_window, text="Save", command=save_product, bg="#f5deb3").place(x=180, y=165)
    Button(new_window, text="Delete Selected", command=delete_product, bg="#f5deb3").place(x=280, y=165)

    update_list()


Button(home_window, text="Continue", command=add_product).place(x=210, y=230)
Button(home_window, text="Exit", command=home_window.destroy).place(x=220, y=270)

home_window.mainloop()
