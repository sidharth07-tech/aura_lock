import tkinter as tk
from tkinter import messagebox, scrolledtext
import datetime
import base64

# --- SETTINGS ---
SECRET_KEY = "python123"
FILE_NAME = "app_vault.txt"
BG_COLOR = "#2C3E50"  # Dark Blue-Grey
FG_COLOR = "#ECF0F1"  # Off-White
ACCENT_COLOR = "#3498DB" # Bright Blue

# --- CORE FUNCTIONS ---
def encrypt(text):
    return base64.b64encode(text.encode()).decode()

def decrypt(scrambled_text):
    try:
        return base64.b64decode(scrambled_text.encode()).decode()
    except:
        return "[Corrupted Data]"

def save_entry():
    if pwd_entry.get() != SECRET_KEY:
        messagebox.showerror("Security", "Incorrect Password! Access Denied.")
        return

    mood = mood_entry.get()
    story = story_text.get("1.0", tk.END).strip()
    
    if not mood or not story:
        messagebox.showwarning("Incomplete", "Please share your mood and story.")
        return

    now = datetime.datetime.now()
    timestamp = now.strftime("%A, %d-%b-%Y | %I:%M %p")
    full_entry = f"[{timestamp}]\nMOOD: {mood}\nSTORY: {story}\n"
    
    with open(FILE_NAME, "a") as f:
        f.write(encrypt(full_entry) + "\n")
    
    messagebox.showinfo("Locked", "Your entry is now encrypted.")
    mood_entry.delete(0, tk.END)
    story_text.delete("1.0", tk.END)

def view_history():
    if pwd_entry.get() != SECRET_KEY:
        messagebox.showerror("Security", "You need the correct password to read the vault!")
        return

    try:
        with open(FILE_NAME, "r") as f:
            lines = f.readlines()
            
        history_win = tk.Toplevel(app)
        history_win.title("🔓 Unlocked History")
        history_win.geometry("450x500")
        history_win.configure(bg=BG_COLOR)
        
        display = scrolledtext.ScrolledText(history_win, width=50, height=25, bg="#34495E", fg=FG_COLOR, font=("Consolas", 10))
        display.pack(padx=15, pady=15)

        for line in lines:
            if line.strip():
                display.insert(tk.END, decrypt(line.strip()) + "\n" + ("="*35) + "\n")
        
        display.configure(state='disabled')
    except FileNotFoundError:
        messagebox.showinfo("Empty", "The vault is currently empty.")

# --- DESIGNED UI SETUP ---
app = tk.Tk()
app.title("🛡️ Secure Vibe Vault")
app.geometry("400x600")
app.configure(bg=BG_COLOR)

# Custom Header
tk.Label(app, text="SECURE LOGIN", font=("Verdana", 14, "bold"), bg=BG_COLOR, fg=ACCENT_COLOR).pack(pady=20)

# Password Section (The Login)
tk.Label(app, text="Master Password", bg=BG_COLOR, fg=FG_COLOR).pack()
pwd_entry = tk.Entry(app, show="●", justify='center', font=("Arial", 12), width=20, bd=0)
pwd_entry.pack(pady=10)
tk.Frame(app, height=2, width=200, bg=ACCENT_COLOR).pack() # Decorative line

# Input Sections
tk.Label(app, text="Current Vibe", bg=BG_COLOR, fg=FG_COLOR).pack(pady=10)
mood_entry = tk.Entry(app, justify='center', font=("Arial", 11), width=30)
mood_entry.pack()

tk.Label(app, text="Your Thoughts", bg=BG_COLOR, fg=FG_COLOR).pack(pady=10)
story_text = tk.Text(app, height=8, width=35, bg="#34495E", fg=FG_COLOR, insertbackground="white", font=("Arial", 10))
story_text.pack(padx=20)

# Designed Buttons
save_btn = tk.Button(app, text="🔒 ENCRYPT & SAVE", command=save_entry, bg="#27AE60", fg="white", 
                     font=("Arial", 10, "bold"), width=25, bd=0, cursor="hand2")
save_btn.pack(pady=20)

view_btn = tk.Button(app, text="📖 VIEW VAULT", command=view_history, bg=ACCENT_COLOR, fg="white", 
                     font=("Arial", 10, "bold"), width=25, bd=0, cursor="hand2")
view_btn.pack()

app.mainloop()
