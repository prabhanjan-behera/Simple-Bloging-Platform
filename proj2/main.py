# main.py
import os
from tkinter import messagebox, END
import customtkinter as ctk
from PIL import Image
import myblogs
import drafts_manager 

# --- Configuration ---
SAVE_DIRECTORY = r"D:\Simple Blogging Platform\saved posts"
DRAFT_DIRECTORY = r"D:\Simple Blogging Platform\drafts"

os.makedirs(SAVE_DIRECTORY, exist_ok=True)
os.makedirs(DRAFT_DIRECTORY, exist_ok=True)

ctk.set_appearance_mode("system")

def load_icon(path, size=(15, 15)):
    try:
        return ctk.CTkImage(light_image=Image.open(path), size=size)
    except Exception:
        return None

ico1 = load_icon("images/save.png", (15, 15))
ico2 = load_icon("images/draft.png", (15, 15))
ico3 = load_icon("images/user.png", (15, 15))
ico4 = load_icon("images/exit.png", (15, 15))
bg_img = None
try:
    bg_img = ctk.CTkImage(dark_image=Image.open("images/bg.png"), size=(500,500))
except Exception:
    bg_img = None

# --- Application Logic ---

def draft_feature():
    title = E1.get().strip()
    content = E2.get("0.0", "end-1c").strip()

    if not title or not content:
        messagebox.showwarning("Input Required", "Please provide both Title and Content to save a draft.")
        return

    filename = os.path.join(DRAFT_DIRECTORY, f"{title}.txt")
    try:
        with open(filename, "w", encoding="utf-8") as f:
            f.write(content)
        messagebox.showinfo("Draft Saved", f"Draft '{title}' has been saved successfully.")
        # Open the professional drafts management window
        drafts_manager.open_drafts_window(E1, E2, DRAFT_DIRECTORY)
    except Exception as e:
        messagebox.showerror("Error", f"An error occurred while saving the draft: {e}")

def save_post():
    title = E1.get().strip()
    content = E2.get("0.0", END).strip()

    if not title or not content:
        messagebox.showwarning("Incomplete Data", "Title and Content cannot be empty.")
        return

    filename = os.path.join(SAVE_DIRECTORY, f"{title}.txt")
    if os.path.exists(filename):
        if not messagebox.askyesno("Confirm Overwrite", f"A blog titled '{title}' already exists. Overwrite?"):
            return

    try:
        with open(filename, "w", encoding="utf-8") as f:
            f.write(content)
        messagebox.showinfo("Success", "Blog post published successfully.")
        
        # Cleanup: Remove from drafts if it was previously a draft
        draft_path = os.path.join(DRAFT_DIRECTORY, f"{title}.txt")
        if os.path.exists(draft_path):
            os.remove(draft_path)
            
        E1.delete(0, END)
        E2.delete("0.0", END)
    except Exception as e:
        messagebox.showerror("System Error", f"Failed to save blog: {e}")

def view_posts():
    myblogs.open_view_window(E1, E2, "")

# --- UI Layout ---
app = ctk.CTk()
app.geometry("1100x680+300+80")
app.resizable(False, False)
app.title("BlogSphere - Professional Blogging Platform")

if bg_img:
    ctk.CTkLabel(app, image=bg_img, text="").place(x=0, y=0)

ctk.CTkLabel(app, text="Welcome to BlogSphere", text_color="#a75db4",
             font=("Share Tech", 50), corner_radius=20, fg_color="transparent").place(x=300, y=15)

ctk.CTkLabel(app, text="Every blog is a chance to inspire, to connect, and to make a difference.",
             text_color="white", font=("Share Tech", 22), corner_radius=20, fg_color="transparent").place(x=240, y=70)

frame = ctk.CTkFrame(app, width=500, height=520, corner_radius=20,
                     fg_color="transparent", border_color="#a75db4", border_width=3)
frame.place(x=300, y=120)

ctk.CTkLabel(frame, text="------ Create New Post ------", text_color="white",
             font=("Share Tech", 28)).place(x=43, y=12)

ctk.CTkLabel(frame, text="Blog Title:", text_color="white", font=("Share Tech", 18)).place(x=25, y=45)
E1 = ctk.CTkEntry(frame, width=450, height=30, placeholder_text="Enter title here...", font=("Share Tech", 15),
                  text_color="white", border_color="white", border_width=2, fg_color="#1e1e1e")
E1.place(x=25, y=70)

ctk.CTkLabel(frame, text="Blog Content:", text_color="white", font=("Share Tech", 18)).place(x=25, y=100)
E2 = ctk.CTkTextbox(frame, width=450, height=300, font=("Share Tech", 15),
                    text_color="white", border_color="white", border_width=2)
E2.place(x=25, y=130)

ctk.CTkButton(frame, text="Publish", command=save_post, width=100,
              fg_color="transparent", image=ico1, border_color="#a75db4",
              border_width=2).place(x=65, y=440)

ctk.CTkButton(frame, text="Draft", command=draft_feature, width=100,
              fg_color="transparent", image=ico2, border_color="#a75db4",
              border_width=2).place(x=165, y=440)

ctk.CTkButton(frame, text="My Library", command=view_posts, width=100,
              fg_color="transparent", image=ico3, border_color="#a75db4",
              border_width=2).place(x=265, y=440)

ctk.CTkButton(frame, text="Exit", command=app.destroy, width=100,
              fg_color="transparent", image=ico4, border_color="#a75db4",
              border_width=2).place(x=365, y=440)

app.mainloop()