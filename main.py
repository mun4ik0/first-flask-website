from flask import Flask, render_template
from pathlib import Path
import webbrowser

app = Flask(__name__)
TEMPLATES_DIR : Path = Path(__file__).resolve().parent / "templates"
TOTAL_PAGES: int = len(list(TEMPLATES_DIR.glob("index_*.html")))
URL : str = "http://127.0.0.1:5000/index/1"

@app.route('/index/<int:page>')
def index(page):
    return render_template(
                           f'index_{page}.html',
                           num=page,
                           title="Основы Python для начинающих",
                           h1=f"Основы Python для начинающих #{page}",
                           total = TOTAL_PAGES
                           )
@app.route('/about')
def about():
    return render_template("about.html",total=TOTAL_PAGES)

if __name__ == "__main__":
    webbrowser.open(URL)
    app.run()

    