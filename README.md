# QR Code Generator (Python)

A simple Python project that generates QR codes from user input URLs and saves them as image files.

---

## 🚀 Features
- Generate QR codes from URLs
- Input validation for URLs
- Prevents file overwrite
- Saves output in a separate folder
- Simple menu-based interface

---

## 📦 Requirements

Install dependency:
pip install qrcode[pil]

---

## ▶️ How to Run

python qr_generator.py

---

## 💡 How it works
1. Run the program  
2. Choose "Generate QR"  
3. Enter a valid URL  
4. Enter file name  
5. QR code will be saved in `/output` folder  

---

## 📁 Project Structure

qr genrator/
│
├── qr_generator.py
├── README.md
└── output/

---

## ⚠️ Notes
- Only valid URLs (with http/https) are accepted  
- Existing file names are not overwritten  

---

## I built this project to practice:

GUI development with Tkinter
Managing application state
Implementing features like filtering, searching, and persistence
