import tkinter as tk
from tkinter import messagebox
import json
import os

class ContactBook:
    def __init__(self, master):
        self.master = master
        master.title("Tkinter Contact Book")
        master.geometry("500x550")
        master.config(bg="#f0f0f0")

        self.contacts = []
        self.filename = "contacts.json"
        self.load_contacts()

        self.setup_ui()
        self.update_contact_listbox()

    def load_contacts(self):
        if os.path.exists(self.filename):
            try:
                with open(self.filename, 'r') as f:
                    self.contacts = json.load(f)
            except Exception:
                self.contacts = []

    def save_contacts(self):
        with open(self.filename, 'w') as f:
            json.dump(self.contacts, f, indent=4)

    def setup_ui(self):
        input_frame = tk.Frame(self.master, bg="#e0e0e0", padx=10, pady=10)
        input_frame.pack(pady=10, padx=10, fill="x")

        tk.Label(input_frame, text="Name:", bg="#e0e0e0").grid(row=0, column=0, sticky="w", pady=2)
        self.name_entry = tk.Entry(input_frame, width=30)
        self.name_entry.grid(row=0, column=1, padx=5, pady=2)

        tk.Label(input_frame, text="Phone:", bg="#e0e0e0").grid(row=1, column=0, sticky="w", pady=2)
        self.phone_entry = tk.Entry(input_frame, width=30)
        self.phone_entry.grid(row=1, column=1, padx=5, pady=2)

        tk.Label(input_frame, text="Email:", bg="#e0e0e0").grid(row=2, column=0, sticky="w", pady=2)
        self.email_entry = tk.Entry(input_frame, width=30)
        self.email_entry.grid(row=2, column=1, padx=5, pady=2)

        tk.Label(input_frame, text="Address:", bg="#e0e0e0").grid(row=3, column=0, sticky="w", pady=2)
        self.address_entry = tk.Entry(input_frame, width=30)
        self.address_entry.grid(row=3, column=1, padx=5, pady=2)

        btn_frame = tk.Frame(self.master, bg="#f0f0f0")
        btn_frame.pack(pady=5, padx=10, fill="x")

        tk.Button(btn_frame, text="Add New Contact", command=self.add_contact, bg="#4CAF50", fg="white").pack(side=tk.LEFT, padx=5, pady=5)
        tk.Button(btn_frame, text="Update Contact", command=self.update_contact, bg="#FFC107", fg="black").pack(side=tk.LEFT, padx=5, pady=5)
        tk.Button(btn_frame, text="Delete Contact", command=self.delete_contact, bg="#F44336", fg="white").pack(side=tk.LEFT, padx=5, pady=5)

        search_list_frame = tk.Frame(self.master, bg="#f0f0f0")
        search_list_frame.pack(pady=10, padx=10, fill="both", expand=True)

        tk.Label(search_list_frame, text="Search:", bg="#f0f0f0").pack(pady=5)
        self.search_entry = tk.Entry(search_list_frame, width=40)
        self.search_entry.pack(pady=2, padx=10, fill="x")
        self.search_entry.bind('<KeyRelease>', self.search_contact)

        list_frame = tk.Frame(search_list_frame)
        list_frame.pack(pady=10, fill="both", expand=True)
        
        self.contact_listbox = tk.Listbox(list_frame, height=15)
        self.contact_listbox.pack(side=tk.LEFT, fill="both", expand=True)
        self.contact_listbox.bind('<<ListboxSelect>>', self.select_contact)

        scrollbar = tk.Scrollbar(list_frame, orient=tk.VERTICAL, command=self.contact_listbox.yview)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.contact_listbox.config(yscrollcommand=scrollbar.set)

    def add_contact(self):
        name = self.name_entry.get().strip()
        phone = self.phone_entry.get().strip()
        email = self.email_entry.get().strip()
        address = self.address_entry.get().strip()

        if name and phone:
            new_contact = {'name': name, 'phone': phone, 'email': email, 'address': address}
            self.contacts.append(new_contact)
            self.save_contacts()
            self.clear_entries()
            self.update_contact_listbox()
            messagebox.showinfo("Success", f"Contact '{name}' added successfully.")
        else:
            messagebox.showwarning("Warning", "Name and Phone are required.")

    def update_contact_listbox(self, filtered_contacts=None):
        self.contact_listbox.delete(0, tk.END)
        contact_list = filtered_contacts if filtered_contacts is not None else self.contacts
        
        for contact in contact_list:
            display_text = f"{contact['name']} ({contact['phone']})"
            self.contact_listbox.insert(tk.END, display_text)

    def search_contact(self, event):
        search_term = self.search_entry.get().strip().lower()
        if not search_term:
            self.update_contact_listbox(self.contacts)
            return

        found_contacts = []
        for contact in self.contacts:
            if search_term in contact['name'].lower() or search_term in contact['phone']:
                found_contacts.append(contact)
        
        self.update_contact_listbox(found_contacts)

    def select_contact(self, event):
        try:
            selected_index = self.contact_listbox.curselection()
            if not selected_index:
                return
            
            selected_display = self.contact_listbox.get(selected_index[0])
            name_only = selected_display.split('(')[0].strip()
            
            selected_contact = next(c for c in self.contacts if c['name'] == name_only)
            
            self.clear_entries()
            self.name_entry.insert(0, selected_contact['name'])
            self.phone_entry.insert(0, selected_contact['phone'])
            self.email_entry.insert(0, selected_contact['email'])
            self.address_entry.insert(0, selected_contact['address'])

        except Exception:
            self.clear_entries()

    def update_contact(self):
        try:
            selected_index = self.contact_listbox.curselection()
            if not selected_index:
                messagebox.showwarning("Warning", "Please select a contact to update.")
                return

            selected_display = self.contact_listbox.get(selected_index[0])
            name_only = selected_display.split('(')[0].strip()
            
            original_index = next(i for i, c in enumerate(self.contacts) if c['name'] == name_only)

            new_name = self.name_entry.get().strip()
            new_phone = self.phone_entry.get().strip()
            new_email = self.email_entry.get().strip()
            new_address = self.address_entry.get().strip()

            if not (new_name and new_phone):
                messagebox.showwarning("Warning", "Name and Phone cannot be empty.")
                return

            self.contacts[original_index] = {
                'name': new_name,
                'phone': new_phone,
                'email': new_email,
                'address': new_address
            }
            
            self.save_contacts()
            self.clear_entries()
            self.update_contact_listbox()
            messagebox.showinfo("Success", f"Contact '{new_name}' updated successfully.")

        except Exception:
            messagebox.showerror("Error", "Could not update contact. Ensure a contact is selected and valid data is entered.")

    def delete_contact(self):
        try:
            selected_index = self.contact_listbox.curselection()
            if not selected_index:
                messagebox.showwarning("Warning", "Please select a contact to delete.")
                return

            selected_display = self.contact_listbox.get(selected_index[0])
            name_only = selected_display.split('(')[0].strip()
            
            confirm = messagebox.askyesno("Confirm Delete", f"Are you sure you want to delete contact '{name_only}'?")
            if confirm:
                original_index = next(i for i, c in enumerate(self.contacts) if c['name'] == name_only)
                self.contacts.pop(original_index)
                
                self.save_contacts()
                self.clear_entries()
                self.update_contact_listbox()
                messagebox.showinfo("Success", f"Contact '{name_only}' deleted.")

        except Exception:
            messagebox.showerror("Error", "Could not delete contact.")

    def clear_entries(self):
        self.name_entry.delete(0, tk.END)
        self.phone_entry.delete(0, tk.END)
        self.email_entry.delete(0, tk.END)
        self.address_entry.delete(0, tk.END)

if __name__ == '__main__':
    root = tk.Tk()
    app = ContactBook(root)
    root.mainloop()