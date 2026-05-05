# ⌨️ Keylogger Tool (Task 04)

🚀 Built as part of my Cybersecurity Internship at SkillCraft Technology

---

## 📌 Overview

This project is a Python-based application that demonstrates **keylogging in a controlled and ethical environment**.

It captures and logs keystrokes **within the application window only**, helping illustrate how input monitoring works in cybersecurity.

---

## ⚠️ Disclaimer

This project is developed **strictly for educational purposes** to understand how keylogging works in a secure and controlled environment.

It does **not** monitor system-wide input or operate in the background.

---

## ✨ Features

* ⌨️ Capture keystrokes within the application
* 👁️ Live display of typed keys
* 💾 Save logs to a file (`keylog.txt`)
* 📄 View saved logs in a separate window
* 🧹 Clear logs functionality
* 🎨 Clean and user-friendly GUI

---

## 🧠 How It Works

The application listens for keyboard events **only when the app window is active**.

### 🔁 Flow

```text id="h3n8hz"
User presses key → Event captured → Displayed → Saved to file
```

### 🧪 Example Output

```text id="9b1y6x"
hello[space]world123
```

---

## 💻 Tech Stack

* **Python**
* **Tkinter (GUI)**
* **File Handling**

---

## 🚀 Getting Started

### 1️⃣ Clone the Repository

```bash id="p5n3xt"
git clone https://github.com/akashrajkumar1001/SCT_CS_4.git
```

### 2️⃣ Navigate to the Project Folder

```bash id="v6bfx3"
cd SCT_CS_4
```

### 3️⃣ Run the Application

```bash id="8l1n2d"
python main.py
```

---

## 📂 Output File

```text id="c1k3ab"
keylog.txt
```

This file stores all recorded keystrokes.

---

## 📸 Demo

![App Screenshot](screenshot.png)

---

## 📈 Future Improvements

* ⏱ Add timestamps for each keystroke
* 📊 Analyze typing patterns
* 🎨 Improve UI (hacker-style theme)
* 🔐 Encrypt stored logs
* 🌐 Convert into a web-based tool

---

## 🔐 Key Learnings

* Understanding keyboard event handling
* Controlled input monitoring
* Ethical considerations in cybersecurity
* Building secure and transparent tools

---

## 👨‍💻 Author

**Akash Rajkumar**
