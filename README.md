# 🔗 Flask URL Shortener
A simple and modern **URL Shortener** built with **Python Flask**. This application allows users to shorten long URLs, generate QR codes, track click counts, and manage shortened links through a responsive dashboard.


## 📌 Features
* ✅ Shorten long URLs
* ✅ Custom URL aliases
* ✅ Automatic QR code generation
* ✅ Click tracking
* ✅ Dashboard to manage URLs
* ✅ URL statistics page
* ✅ Copy shortened URL to clipboard
* ✅ Delete shortened URLs
* ✅ Responsive Bootstrap 5 interface
* ✅ SQLite database


# 🚀 Getting Started
## 1. Clone the Repository
```bash
git clone https://github.com/rushantdalvi/url-shortener.git
cd url-shortener
```

Or simply download the project and extract it.

## 2. Install Dependencies
```bash
pip install -r requirements.txt
```

## 3. Run the Application
```bash
python app.py
```
You should see output similar to:
```text
* Serving Flask app 'app'
* Debug mode: on
* Running on http://127.0.0.1:5000
```
## 4. Open in Browser
Visit:
```
http://127.0.0.1:5000
```

# 💻 Usage
### Create a Short URL
1. Enter a valid URL.
2. Optionally enter a custom alias.
3. Click **Generate Short URL**.
4. Copy the generated URL.
5. Download the generated QR code.

### Dashboard
Open:
```
http://127.0.0.1:5000/dashboard
```
The dashboard displays:
* Original URL
* Short URL
* Click count
* QR code preview
* Statistics
* Delete action


### Statistics
Each shortened URL has its own statistics page displaying:
* Original URL
* Short URL
* Total clicks
* Created date
* Last visited date
* QR code


# 📊 Database
The application automatically creates:
```
database.db
```

Table:
* `urls`

Columns:
* id
* original_url
* short_code
* clicks
* qr_path
* created_at
* last_clicked
* title
* description
* is_active


# 📸 Screenshots
<img width="1346" height="567" alt="home" src="https://github.com/user-attachments/assets/76a95f33-5a5c-4cb8-ba11-3a7749cb3105" />
<img width="714" height="537" alt="home2" src="https://github.com/user-attachments/assets/0c70fa30-c6a6-4163-ba5b-8ea79468ed24" />
<img width="1345" height="565" alt="dashboard" src="https://github.com/user-attachments/assets/53626f8e-0fc7-41ad-bd07-d210013f6cdf" />
<img width="799" height="598" alt="stats" src="https://github.com/user-attachments/assets/d01bd2a9-ce5f-4bfe-89bc-03976bf07768" />

