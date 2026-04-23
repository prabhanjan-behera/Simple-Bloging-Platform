# drafts_manager.py
import os
from tkinter import messagebox, END
import customtkinter as ctk

def open_drafts_window(title_entry, content_textbox, draft_dir):
    draft_window = ctk.CTkToplevel()
    draft_window.title("Draft Management")
    draft_window.geometry("450x500+500+180")
    draft_window.grab_set()

    ctk.CTkLabel(draft_window, text="Saved Drafts", font=("Arial", 22, "bold")).pack(pady=15)

    listbox = ctk.CTkTextbox(draft_window, width=400, height=250, font=("Arial", 13))
    listbox.pack(pady=5)

    def get_selection():
        try:
            line_idx = listbox.index("insert").split('.')[0]
            selection = listbox.get(f"{line_idx}.0", f"{line_idx}.end").strip()
            if not selection or selection == "No drafts found.":
                messagebox.showwarning("Selection Required", "Please select a draft from the list.")
                return None
            return selection
        except Exception:
            return None

    def refresh_list():
        listbox.configure(state="normal")
        listbox.delete("0.0", END)
        if not os.path.exists(draft_dir):
            os.makedirs(draft_dir)
        files = [f for f in os.listdir(draft_dir) if f.endswith(".txt")]
        if not files:
            listbox.insert(END, "No drafts found.")
        else:
            for f in files:
                listbox.insert(END, f[:-4] + "\n")
        listbox.configure(state="disabled")

    def load_selected_draft():
        selection = get_selection()
        if selection:
            filepath = os.path.join(draft_dir, f"{selection}.txt")
            try:
                with open(filepath, "r", encoding="utf-8") as f:
                    data = f.read()
                
                title_entry.delete(0, END)
                title_entry.insert(0, selection)
                content_textbox.delete("0.0", END)
                content_textbox.insert("0.0", data)
                
                draft_window.destroy()
                messagebox.showinfo("Loaded", f"Draft '{selection}' has been restored to the editor.")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to load draft: {e}")

    def delete_selected_draft():
        selection = get_selection()
        if selection:
            if messagebox.askyesno("Confirm Deletion", f"Are you sure you want to permanently delete '{selection}'?"):
                try:
                    os.remove(os.path.join(draft_dir, f"{selection}.txt"))
                    refresh_list()
                    messagebox.showinfo("Deleted", "Draft deleted successfully.")
                except Exception as e:
                    messagebox.showerror("Error", f"Could not delete file: {e}")

    # --- Buttons ---
    btn_frame = ctk.CTkFrame(draft_window, fg_color="transparent")
    btn_frame.pack(pady=20)

    ctk.CTkButton(btn_frame, text="Restore Draft", command=load_selected_draft, 
                  fg_color="#a75db4", hover_color="#8a4a94", width=120).grid(row=0, column=0, padx=5, pady=5)
    
    ctk.CTkButton(btn_frame, text="Delete", command=delete_selected_draft, 
                  fg_color="#e74c3c", hover_color="#c0392b", width=120).grid(row=0, column=1, padx=5, pady=5)
    
    ctk.CTkButton(btn_frame, text="Close", command=draft_window.destroy, 
                  fg_color="gray", width=250).grid(row=1, column=0, columnspan=2, pady=10)

    refresh_list()