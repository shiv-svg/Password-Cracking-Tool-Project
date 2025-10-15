import tkinter as tk
from tkinter import filedialog,messagebox
import hashlib
import threading

def start_cracking():
    hash_to_crack = hash_entry.get().strip()
    if not hash_to_crack:
        messagebox.showerror("Input Error", "Please enter a hash to crack.")
        return  
    
    wordlist_path = filedialog.askopenfilename(title="Select Wordlist File")
    if not wordlist_path:
        messagebox.showerror("Input Error", "Please select a wordlist file.")
        return
    
    def crack():
        found = False
        with open(wordlist_path, 'r') as file:
            for word in file:
                word = word.strip()
                hashed = hashlib.md5(word.encode()).hexdigest()
                result_text.insert(tk.END, f"Trying: {word} -> {hashed}\n")
                result_text.see(tk.END)
                if hashed == hash_to_crack:
                    result_text.insert(tk.END, f"Password found: {word}\n")
                    found = True
                    break
        if not found:
            result_text.insert(tk.END, "Password not found in the wordlist.\n")

    threading.Thread(target=crack).start()

root = tk.Tk()
root.title("Password Cracker")
root.geometry("600x500")

tk.Label(root, text="Enter MD5 Hash:").pack(pady=10)

hash_entry = tk.Entry(root, width=50)
hash_entry.pack(pady=5)

tk.Button(root, text="Select Wordlist and Start Cracking", command=start_cracking).pack(pady=10)

result_text = tk.Text(root, height=20, width=70)
result_text.pack(pady=10)

root.mainloop()