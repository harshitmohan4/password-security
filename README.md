# 🔐 Password Security & Authentication Fundamentals – Week 1 Task 2

## Project Overview

This project explores the fundamentals of password security and authentication mechanisms. It covers common password attack techniques, the difference between hashing and encryption, best practices for secure credential storage, and includes a working Python demonstration script using bcrypt.

This is part of **Week 1 – Task 2** of the Cybersecurity Internship program.

---

## 🎯 Objectives

- Understand common password attacks (brute force, dictionary, credential stuffing)
- Analyze hashing vs encryption for password storage
- Build a secure password hashing and verification script in Python
- Document best practices for authentication security

---

## 🛠️ Tools & Technologies

| Tool / Library | Purpose |
|---------------|---------|
| Python 3.x | Scripting language |
| bcrypt | Secure password hashing with salt |
| getpass | Secure password input (no echo) |

---

## ⚙️ Setup Instructions

### Prerequisites
- Python 3.7 or above installed
- pip (Python package manager)

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run the Demo Script

```bash
python src/password_hasher.py
```

The script will:
1. Prompt you to enter a password
2. Hash it securely using bcrypt with an auto-generated salt
3. Display the hashed output
4. Ask you to verify a password against the stored hash
5. Confirm whether the password matches or not

---

## 📁 Repository Structure

```
password-security/
│
├── README.md                  # Project overview and setup guide
│
├── docs/
│   └── REPORT.md              # Full research report
│
├── src/
│   └── password_hasher.py     # Python bcrypt demo script
│
├── requirements.txt           # Python dependencies
│
└── assets/
    └── demo_output.txt        # Terminal output evidence
```

---

## 📄 Key Documents

- 📋 [Full Research Report](docs/REPORT.md)
- 💻 [Password Hashing Script](src/password_hasher.py)
- 🖥️ [Demo Output](assets/demo_output.txt)

---

## 👤 Author

**Harshit**
MCA – Cybersecurity Specialization | Jain University, Bangalore
Cybersecurity Internship – Week 1, Task 2
