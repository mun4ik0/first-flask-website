# First Flask Website

Multi-page Python reference guide built with Flask.

## Features
- Dynamic lesson routing via `/index/<page>`
- Automatic lesson count based on HTML files in `templates/`
- Opens `http://127.0.0.1:5000` in the default browser on startup
- Includes an `/about` page

## Structure
```text
first-flask-website/
├── static/
│   └── css/
│       ├── about.css
│       ├── root.css
│       └── style.css
├── templates/
│   ├── about.html
│   ├── index.html
│   ├── index_1.html
│   ├── ...
│   └── index_10.html
├── main.py
└── requirements.txt
```

## Setup
```bash
git clone https://github.com<username>/first-flask-website.git
cd first-flask-website
pip install -r requirements.txt
python main.py
```
