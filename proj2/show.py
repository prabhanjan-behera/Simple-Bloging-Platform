# show.py
import os
from tkinter import messagebox, END
import customtkinter as ctk
from PIL import Image

ctk.set_appearance_mode("System")

def load_icon(path, size=(15,15)):
    try:
        return ctk.CTkImage(light_image=Image.open(path), size=size)
    except Exception:
        return None

ico_save = load_icon("images/save.png", (15,15))
ico_edit = load_icon("images/edit.png", (15,15))
ico_close = load_icon("images/close.png", (15,15))

def open_blog_window(title, content, save_directory, parent=None):
    blog_window = ctk.CTkToplevel(parent)
    blog_window.title(title)
    blog_window.geometry("600x500+500+200")
    blog_window.resizable(False, False)
    blog_window.grab_set()

    # Textbox read-only by default
    text_box = ctk.CTkTextbox(blog_window, width=560, height=350, font=("Arial", 14))
    text_box.place(x=20, y=20)
    text_box.insert("0.0", content)
    text_box.configure(state="disabled")

    is_editing = {"val": False}

    def toggle_edit_save():
        if not is_editing["val"]:
            # switch to edit mode
            text_box.configure(state="normal")
            edit_btn.configure(text="Save", image=ico_save)
            is_editing["val"] = True
        else:
            # save content back
            new_content = text_box.get("0.0", "end-1c").strip()
            filepath = os.path.join(save_directory, f"{title}.txt")
            try:
                with open(filepath, "w", encoding="utf-8") as f:
                    f.write(new_content)
                messagebox.showinfo("Success", "Blog edited successfully.")
                text_box.configure(state="disabled")
                edit_btn.configure(text="Edit", image=ico_edit)
                is_editing["val"] = False
            except Exception as e:
                messagebox.showerror("Error", f"Failed to save: {e}")

    edit_btn = ctk.CTkButton(blog_window, text="Edit", command=toggle_edit_save, width=100, image=ico_edit,
                             fg_color="transparent", border_color="#a75db4", border_width=2)
    edit_btn.place(x=120, y=400)

    close_btn = ctk.CTkButton(blog_window, text="Close", command=blog_window.destroy, width=100, image=ico_close,
                              fg_color="transparent", border_color="#a75db4", border_width=2)
    close_btn.place(x=300,y=400)