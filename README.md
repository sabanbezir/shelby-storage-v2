# ⚡ Shelby Storage V2
A modern, minimalist cloud storage system with a neon-aesthetic interface. Powered by Python (Flask) for high-speed file uploads and downloads.

## 🚀 Features
- **Neon Dark UI:** Elegant, eye-friendly night mode interface.
- **Fast Upload:** Drag-and-drop or select-to-upload functionality.
- **Unique Links:** Conflict-free, direct download links for every file.
- **Lightweight:** Efficient Python backend designed for speed.

---

## 🛠 Installation Guide (Step-by-Step)

Follow these steps to deploy Shelby Storage on your own server:

### 1. Clone the Repository
```bash
git clone [https://github.com/sabanbezir/shelby-storage-v2.git](https://github.com/sabanbezir/shelby-storage-v2.git)
cd shelby-storage-v2
2. Set Up Virtual Environment (Recommended)
Keep your system clean by using a virtual environment:

Bash
python3 -m venv venv
source venv/bin/activate
3. Install Dependencies
Bash
pip install flask flask-cors
4. Run the System
Bash
python app.py
Your storage is now live at http://YOUR_SERVER_IP:5000!

🛡️ Security Note
This system is currently in development. For production environments, it is recommended to use a WSGI server (like Gunicorn) and Nginx as a reverse proxy.

Developer: sabanbezir
