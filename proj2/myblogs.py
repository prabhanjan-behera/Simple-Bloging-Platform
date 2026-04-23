# myblogs.py
import os
from tkinter import messagebox, StringVar, END
import customtkinter as ctk
from PIL import Image
import show

SAVE_DIRECTORY = r"D:\Simple Blogging Platform\saved posts"
os.makedirs(SAVE_DIRECTORY, exist_ok=True)
ctk.set_appearance_mode("dark")

def load_icon(path, size=(15,15)):
    try:
        return ctk.CTkImage(light_image=Image.open(path), size=size)
    except Exception:
        return None

icon1 = load_icon("images/search.png", (20,20))
icon2 = load_icon("images/open.png", (15,15))
icon3 = load_icon("images/delete.png", (15,15))
icon4 = load_icon("images/go-back.png", (15,15))

def open_view_window(title_entry, content_textbox, placeholder_text):
    # create new window
    view_window = ctk.CTkToplevel()
    view_window.title("My Blogs")
    view_window.geometry("500x450+400+200")
    view_window.resizable(False, False)
    view_window.grab_set()

    # Search
    search_var = StringVar()
    ctk.CTkLabel(view_window, text="Search by title:", font=("Share Tech",16)).place(x=10,y=10)
    search_entry = ctk.CTkEntry(view_window, width=300, textvariable=search_var)
    search_entry.place(x=80, y=40)

    # Listbox to display blogs (use CTkTextbox as simple list substitute or listbox)
    listbox = ctk.CTkTextbox(view_window, width=360, height=200, corner_radius=6)
    listbox.place(x=20, y=80)
    # We'll maintain a simple list of filenames
    listbox.configure(state="disabled")

    def load_posts():
        listbox.configure(state="normal")
        listbox.delete("0.0", END)
        keyword = search_var.get().strip().lower()
        files = [f for f in os.listdir(SAVE_DIRECTORY) if f.endswith(".txt")]
        displayed = []
        for f in files:
            title = f[:-4]
            if keyword in title.lower():
                listbox.insert(END, title + "\n")
                displayed.append(title)
        listbox.configure(state="disabled")
        return displayed

    displayed_titles = load_posts()

    # Open selected blog
    def open_selected():
        # get selected line in textbox
        try:
            selection = listbox.get("sel.first", "sel.last").strip()
        except Exception:
            # fallback: get current line under cursor
            idx = listbox.index("insert").split('.')[0]
            try:
                line = listbox.get(f"{idx}.0", f"{idx}.end").strip()
                selection = line
            except Exception:
                selection = ""

        if not selection:
            messagebox.showwarning("No Selection", "Please select a blog to open.")
            return

        filepath = os.path.join(SAVE_DIRECTORY, f"{selection}.txt")
        if not os.path.exists(filepath):
            messagebox.showwarning("Not Found", "Selected blog file not found.")
            load_posts()
            return

        with open(filepath, "r", encoding="utf-8") as f:
            content = f.read()

        # open the show window
        show.open_blog_window(selection, content, SAVE_DIRECTORY, parent=view_window)

    # Delete selected blog
    def delete_selected():
        # similar selection retrieval
        try:
            selection = listbox.get("sel.first", "sel.last").strip()
        except Exception:
            idx = listbox.index("insert").split('.')[0]
            try:
                line = listbox.get(f"{idx}.0", f"{idx}.end").strip()
                selection = line
            except Exception:
                selection = ""

        if not selection:
            messagebox.showwarning("No Selection", "Please select a blog to delete.")
            return

        if messagebox.askyesno("Confirmation", f"Are you sure you want to delete '{selection}'?"):
            try:
                os.remove(os.path.join(SAVE_DIRECTORY, f"{selection}.txt"))
                messagebox.showinfo("Deleted", f"Blog '{selection}' has been deleted.")
                load_posts()
            except Exception as e:
                messagebox.showerror("Error", f"Failed to delete: {e}")

    # Buttons
    ctk.CTkButton(view_window, text="Load", command=load_posts, width=40, image=icon1).place(x=390, y=40)
    ctk.CTkButton(view_window, text="Open", command=open_selected, width=100, image=icon2).place(x=20, y=300)
    ctk.CTkButton(view_window, text="Delete", command=delete_selected, width=100, image=icon3).place(x=140, y=300)
    ctk.CTkButton(view_window, text="Close", command=view_window.destroy, width=100, image=icon4).place(x=260, y=300)

    # on first open fill list
