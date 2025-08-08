import base64
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from PIL import Image, ImageTk
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import os  # Required for opening the PDF

# Path to the PDF file
PROJECT_PDF_PATH = r"C:\Users\chand\OneDrive\Desktop\Audio-stegonography\Project_Information[1].pdf"  # Update this path to match your PDF's location

# GUI Setup
root = tk.Tk()
root.title("Audio Steganography")
root.geometry("1200x800")
root.configure(bg="#f0f8ff")  # Light background for modern appearance

def center_page(page):
    page.grid(row=0, column=0, sticky="nsew")
    root.grid_rowconfigure(0, weight=1)
    root.grid_columnconfigure(0, weight=1)

# Open Project PDF
def open_project_pdf():
    try:
        os.startfile(PROJECT_PDF_PATH)  # Opens the PDF using the default viewer
    except Exception as e:
        messagebox.showerror("Error", f"Failed to open PDF: {e}")

# Navigate to specific page
def go_to_page(page):
    page.tkraise()

# Navigate to Main Page
def go_to_main_page():
    go_to_page(main_page)

# File Browsing
def browse_file(file_type, entry_widget):
    filetypes = [("All Files", "*.*")]
    if file_type == "wav":
        filetypes = [("WAV files", "*.wav")]
    elif file_type == "encrypted":
        filetypes = [("Encrypted files", "*.enc")]
    file_path = filedialog.askopenfilename(filetypes=filetypes)
    if file_path:
        entry_widget.delete(0, tk.END)
        entry_widget.insert(0, file_path)

# Send Email
def send_email(sender_email, receiver_email, smtp_password, subject, body):
    try:
        msg = MIMEMultipart()
        msg["From"] = sender_email
        msg["To"] = receiver_email
        msg["Subject"] = subject

        msg.attach(MIMEText(body, "plain"))

        smtp_server = "smtp.gmail.com"
        smtp_port = 587

        server = smtplib.SMTP(smtp_server, smtp_port)
        server.starttls()
        server.login(sender_email, smtp_password)
        server.sendmail(sender_email, receiver_email, msg.as_string())
        server.quit()
        return True
    except Exception as e:
        messagebox.showerror("Email Error", f"Failed to send email: {e}")
        return False

# Encrypt Submission
def submit_encrypt():
    sender_email = sender_email_entry.get()
    receiver_email = receiver_email_entry.get()
    smtp_password = smtp_password_entry.get()
    text_to_encrypt = encrypting_text_entry.get()
    encrypt_file = encrypt_file_entry.get()

    if not all([sender_email, receiver_email, smtp_password, text_to_encrypt, encrypt_file]):
        messagebox.showerror("Error", "All fields are required!")
        return

    # Encrypt text to Base64
    encrypted_key = base64.b64encode(text_to_encrypt.encode()).decode()

    email_sent = send_email(
        sender_email,
        receiver_email,
        smtp_password,
        "Encryption Key",
        f"Your decryption key is: {encrypted_key}"
    )

    if email_sent:
        progress_bar_encrypt["value"] = 50  # Simulate progress
        root.update_idletasks()
        messagebox.showinfo("Success", "Encryption completed and key sent to receiver!")
        progress_bar_encrypt["value"] = 100
        go_to_main_page()

# Decrypt Submission
def submit_decrypt():
    encrypted_file = decrypt_file_entry.get()
    decryption_key = decrypt_key_entry.get()

    if not all([encrypted_file, decryption_key]):
        messagebox.showerror("Error", "All fields are required!")
        return

    # Simulate decryption process
    try:
        decrypted_text = base64.b64decode(decryption_key).decode()
        progress_bar_decrypt["value"] = 50  # Simulate progress
        root.update_idletasks()
        messagebox.showinfo("Decrypted Text", f"Decrypted text: {decrypted_text}")
        progress_bar_decrypt["value"] = 100
        go_to_main_page()
    except Exception:
        messagebox.showerror("Error", "Invalid decryption key!")

# Main Page
main_page = tk.Frame(root, bg="#f0f8ff")
center_page(main_page)

project_info_btn = tk.Button(main_page, text="Project Info", command=open_project_pdf, bg="#4682b4", fg="white", font=("Arial", 12, "bold"))
project_info_btn.place(relx=0.9, rely=0.05, anchor="center")

try:
    image_path = r"C:\Users\chand\OneDrive\Desktop\Audio-stegonography\image.jpg"
    image = ImageTk.PhotoImage(Image.open(image_path).resize((300, 300)))
    image_label = tk.Label(main_page, image=image, bg="#f0f8ff")
    image_label.image = image  # Keep reference to avoid garbage collection
    image_label.place(relx=0.5, rely=0.3, anchor="center")
except:
    tk.Label(main_page, text="Image Not Found", bg="#d3d3d3", fg="black", width=40, height=20).place(relx=0.5, rely=0.3, anchor="center")

tk.Button(main_page, text="Encrypt", command=lambda: go_to_page(encrypt_page), bg="#32cd32", fg="white", font=("Arial", 14, "bold")).place(relx=0.4, rely=0.7, anchor="center")
tk.Button(main_page, text="Decrypt", command=lambda: go_to_page(decrypt_page), bg="#ff4500", fg="white", font=("Arial", 14, "bold")).place(relx=0.6, rely=0.7, anchor="center")

# Encrypt Page
encrypt_page = tk.Frame(root, bg="#f0f8ff")
center_page(encrypt_page)

# Configure grid to center content
encrypt_page.grid_rowconfigure(0, weight=1)
encrypt_page.grid_rowconfigure(8, weight=1)
encrypt_page.grid_columnconfigure(0, weight=1)
encrypt_page.grid_columnconfigure(4, weight=1)

tk.Label(encrypt_page, text="Sender Email:", anchor="center", bg="#f0f8ff", font=("Arial", 12)).grid(row=1, column=1, padx=10, pady=10, sticky="e")
sender_email_entry = tk.Entry(encrypt_page, width=50)
sender_email_entry.grid(row=1, column=2, padx=10, pady=10)

tk.Label(encrypt_page, text="Receiver Email:", anchor="center", bg="#f0f8ff", font=("Arial", 12)).grid(row=2, column=1, padx=10, pady=10, sticky="e")
receiver_email_entry = tk.Entry(encrypt_page, width=50)
receiver_email_entry.grid(row=2, column=2, padx=10, pady=10)

tk.Label(encrypt_page, text="SMTP Password:", anchor="center", bg="#f0f8ff", font=("Arial", 12)).grid(row=3, column=1, padx=10, pady=10, sticky="e")
smtp_password_entry = tk.Entry(encrypt_page, width=50, show="*")
smtp_password_entry.grid(row=3, column=2, padx=10, pady=10)

tk.Label(encrypt_page, text="Text to Encrypt:", anchor="center", bg="#f0f8ff", font=("Arial", 12)).grid(row=4, column=1, padx=10, pady=10, sticky="e")
encrypting_text_entry = tk.Entry(encrypt_page, width=50)
encrypting_text_entry.grid(row=4, column=2, padx=10, pady=10)

tk.Label(encrypt_page, text="Encrypt File:", anchor="center", bg="#f0f8ff", font=("Arial", 12)).grid(row=5, column=1, padx=10, pady=10, sticky="e")
encrypt_file_entry = tk.Entry(encrypt_page, width=50)
encrypt_file_entry.grid(row=5, column=2, padx=10, pady=10)
tk.Button(encrypt_page, text="Browse", command=lambda: browse_file("wav", encrypt_file_entry), bg="#4682b4", fg="white", font=("Arial", 10)).grid(row=5, column=3, padx=10, pady=10, sticky="w")

progress_bar_encrypt = ttk.Progressbar(encrypt_page, orient="horizontal", length=300, mode="determinate")
progress_bar_encrypt.grid(row=6, column=1, columnspan=2, pady=10)

tk.Button(encrypt_page, text="Encrypt and Submit", command=submit_encrypt, bg="#32cd32", fg="white", font=("Arial", 12, "bold")).grid(row=7, column=1, columnspan=2, pady=10)
tk.Button(encrypt_page, text="Back to Menu", command=go_to_main_page, bg="#4682b4", fg="white", font=("Arial", 12)).grid(row=8, column=1, columnspan=2, pady=10)

# Decrypt Page
decrypt_page = tk.Frame(root, bg="#f0f8ff")
center_page(decrypt_page)

# Configure grid to center content
decrypt_page.grid_rowconfigure(0, weight=1)
decrypt_page.grid_rowconfigure(5, weight=1)
decrypt_page.grid_columnconfigure(0, weight=1)
decrypt_page.grid_columnconfigure(4, weight=1)

tk.Label(decrypt_page, text="Encrypted File:", anchor="center", bg="#f0f8ff", font=("Arial", 12)).grid(row=1, column=1, padx=10, pady=10, sticky="e")
decrypt_file_entry = tk.Entry(decrypt_page, width=50)
decrypt_file_entry.grid(row=1, column=2, padx=10, pady=10)
tk.Button(decrypt_page, text="Browse", command=lambda: browse_file("encrypted", decrypt_file_entry), bg="#4682b4", fg="white", font=("Arial", 10)).grid(row=1, column=3, padx=10, pady=10, sticky="w")

tk.Label(decrypt_page, text="Decryption Key:", anchor="center", bg="#f0f8ff", font=("Arial", 12)).grid(row=2, column=1, padx=10, pady=10, sticky="e")
decrypt_key_entry = tk.Entry(decrypt_page, width=50)
decrypt_key_entry.grid(row=2, column=2, padx=10, pady=10)

progress_bar_decrypt = ttk.Progressbar(decrypt_page, orient="horizontal", length=300, mode="determinate")
progress_bar_decrypt.grid(row=3, column=1, columnspan=2, pady=10)

tk.Button(decrypt_page, text="Decrypt and Submit", command=submit_decrypt, bg="#ff4500", fg="white", font=("Arial", 12, "bold")).grid(row=4, column=1, columnspan=2, pady=10)
tk.Button(decrypt_page, text="Back to Menu", command=go_to_main_page, bg="#4682b4", fg="white", font=("Arial", 12)).grid(row=5, column=1, columnspan=2, pady=10)

# Show Main Page on Startup
go_to_main_page()

# Run Application
root.mainloop()
