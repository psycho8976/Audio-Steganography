# 🔐 Audio Steganography GUI Application

This project is a **Python-based GUI** tool for **Audio Steganography**, enabling users to encrypt messages using Base64, attach them to audio files, and send the encrypted key via email. It includes decryption functionality and a visual interface for user interaction.

---

## 📁 Project Structure

- `main_page`: Landing page with project info, image, and navigation buttons
- `encrypt_page`: Takes input for encryption and sends the encoded key via email
- `decrypt_page`: Accepts key and file to simulate decryption and display original message

---

## 🚀 Features

### ✅ Main Features

- Base64 text encryption
- Email transmission of encryption key
- Decryption using key
- File selection for `.wav` and `.enc` files
- PDF project report viewer (`os.startfile`)
- Visual progress bars for process simulation

### 💡 UI/UX Elements

- Modern light theme (`#f0f8ff`)
- Buttons with custom color styling
- Image loading and display using `PIL`

---

## 🧰 Tech Stack

| Component      | Library/Tool |
|----------------|---------------|
| GUI            | Tkinter       |
| Image Handling | Pillow (PIL)  |
| Email Client   | smtplib, email.mime |
| Encoding       | base64        |
| File Handling  | os, filedialog |
| PDF Viewer     | os.startfile (Windows only) |

---

## 🛠️ Setup Instructions

1. **Install Dependencies**:
    ```bash
    pip install pillow
    ```

2. **Configure Paths** in the script:
    - Update `PROJECT_PDF_PATH` with your local PDF path
    - Update `image_path` with a valid image location

3. **Run the Script**:
    ```bash
    python audio_steganography_gui.py
    ```

---

## 📬 Email Setup Notes

- Works with **Gmail SMTP**
- Use **App Passwords** if 2FA is enabled
- Default server: `smtp.gmail.com:587`

---

## ⚠️ Limitations

- This tool does not yet perform real audio steganography (data embedding in `.wav` files).
- The encryption is only Base64 encoding (not secure for production use).
- Decryption expects the exact Base64 key received via email.

---

## 🧑‍💻 Author

**Chandrakanth**  
Student | Developer | Cybersecurity Enthusiast

---

## 📌 TODO (Future Scope)

- Implement actual audio steganography (e.g., LSB encoding in WAV files)
- Secure encryption (AES/RSA)
- Save encrypted files with embedded data