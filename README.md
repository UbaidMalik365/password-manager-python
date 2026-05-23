# 🔐 Password Manager (Python Tkinter)

A secure and user-friendly Password Manager application built using Python. It provides encrypted credential storage, password generation, and a simple graphical user interface using Tkinter.

---

## 🚀 Features

* 🔑 Secure password encryption (Fernet)
* 🧠 Random strong password generator
* 💾 Store credentials (Website, Username, Password)
* 🗄️ SQLite database integration
* 👁️ Show/Hide password option
* 📋 Copy password to clipboard
* 🎨 Modern Tkinter GUI

---

## 🛠️ Technologies Used

* Python
* Tkinter (GUI)
* SQLite3 (Database)
* Cryptography (Fernet encryption)
* Pyperclip (Clipboard handling)

---

## 📁 Project Structure

```
Password_Manager/
│
├── main.py              # GUI Application
├── encryption.py        # Encryption & Decryption logic
├── database.py          # Database setup
├── generate_key.py      # Key generator (run once)
├── secret.key           # Encryption key (do not upload)
├── passwords.db         # Database file (do not upload)
└── README.md
```

---

## ⚙️ Installation & Setup

### 1. Clone Repository

```bash
git clone https://github.com/yourusername/password-manager-python.git
cd password-manager-python
```

### 2. Install Dependencies

```bash
pip install cryptography pyperclip
```

### 3. Generate Encryption Key

```bash
python generate_key.py
```

### 4. Run Application

```bash
python main.py
```

---

## 🔒 Security Note

* `secret.key` and `passwords.db` are excluded from GitHub for security reasons.
* Passwords are stored in encrypted form using Fernet encryption.

---

## 📸 Screenshot (Optional)

Add your app screenshot here:

```
![App Screenshot](screenshot.png)
```

---

## 👨‍💻 Author

* Developed by: Your Name
* GitHub: https://github.com/yourusername

---

## ⭐ Future Improvements

* Login system (master password)
* Password strength checker
* Dark/light theme switch
* Cloud backup support

---

## 📜 License

This project is open-source and free to use.
