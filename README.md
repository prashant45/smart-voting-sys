# 🗳️ Smart Voting System

A secure and intelligent face-verification-based voting platform built using **Flask**, **DeepFace**, and **HTML/CSS/JS**.
It ensures **voter authenticity** and **fair elections** through facial recognition and admin-controlled vote management.

---

## 🚀 Features

### 👥 Voter Side

* Face-based identity verification using webcam.
* Secure voting interface — voters cannot see results.
* Simple, mobile-friendly UI.
* One vote per verified user.

### 🧑‍💼 Admin Side

* Login-protected admin dashboard.
* Create or edit voting events.
* Add candidates dynamically.
* View live voting results with progress bars.
* Logout functionality for secure sessions.

---

## 🧠 Tech Stack

| Component           | Technology                                |
| ------------------- | ----------------------------------------- |
| Backend             | Python (Flask)                            |
| Face Recognition    | DeepFace                                  |
| Frontend            | HTML, CSS, JavaScript                     |
| Database (optional) | JSON / SQLite                             |
| Deployment          | Localhost or cloud (Render, Heroku, etc.) |

---

## 🛠️ Installation Guide

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/your-username/smart-voting-system.git
cd smart-voting-system
```

### 2️⃣ Install Dependencies

Make sure you have Python 3.8+ installed.

```bash
pip install flask deepface
```

*(For faster testing, you can mock DeepFace verification if needed.)*

### 3️⃣ Run the Application

```bash
python app.py
```

Then open your browser and go to:

```
http://127.0.0.1:5000
```

---

## 🧩 Project Structure

```
smart-voting-system/
│
├── app.py                    # Flask backend
├── static/                   # Optional: for CSS/JS files
├── templates/                # HTML templates
│   ├── index.html            # Face verification + ID input
│   ├── voting.html           # Main voting/admin page
│
├── uploads/                  # Stored user photos (auto-created)
└── README.md                 # You are here
```

---

## 🔐 Admin Login

Access the admin dashboard via:

```
http://127.0.0.1:5000/voting?role=admin
```

### Default Credentials

| Username | Password   |
| -------- | ---------- |
| `admin`  | `admin123` |

---

## 📸 How It Works

1. **Voter uploads or captures their ID photo** (stored securely).
2. **System requests live webcam verification** via DeepFace.
3. **If verified**, user proceeds to the voting page.
4. **Vote is recorded**, but the voter cannot see results.
5. **Admin** can log in to see live results, add candidates, or modify titles.

---

## 📊 Example Screens

| Page          | Description                                |
| ------------- | ------------------------------------------ |
| `index.html`  | ID verification and face matching          |
| `voting.html` | Main voting interface                      |
| `Admin Panel` | Create/manage voting and view live results |

---

## 🧾 Future Improvements

* Encrypted vote storage (SQLite + AES).
* Voter registration and tracking.
* Multi-election support.
* Cloud deployment with HTTPS.

---

## 🤝 Contributing

1. Fork the repo.
2. Create your feature branch:

   ```bash
   git checkout -b feature/new-feature
   ```
3. Commit your changes:

   ```bash
   git commit -m "Add new feature"
   ```
4. Push and open a Pull Request.

---

## 🧑‍💻 Author

**PRASHANT HIREGOUDRA**
📧 [[prashant01589209w@gmail.com](mailto:YourEmail@example.com)]
🌐 [GitHub Profile Link]

---

## 🪪 License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.

---
