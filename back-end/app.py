from flask import Flask, send_from_directory
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

FRONTEND_DIR = os.path.join(BASE_DIR, "..", "front-end")
PAGES_DIR = os.path.join(FRONTEND_DIR, "pages")
STYLES_DIR = os.path.join(FRONTEND_DIR, "styles")
IMAGES_DIR = os.path.join(FRONTEND_DIR, "images")

app = Flask(__name__)

# Home page
@app.route("/")
def home():
    return send_from_directory(FRONTEND_DIR, "index.html")

@app.route("/syllabus")
def syllabus():
    return send_from_directory(PAGES_DIR, "syllabus.html")

@app.route("/about")
def about():
    return send_from_directory(PAGES_DIR, "about.html")

@app.route("/1")
def page_1():
    return send_from_directory(PAGES_DIR, "1.html")


@app.route("/2")
def page_2():
    return send_from_directory(PAGES_DIR, "2.html")

@app.route("/3")
def page_3():
    return send_from_directory(PAGES_DIR, "3.html")


@app.route("/4")
def page_4():
    return send_from_directory(PAGES_DIR, "4.html")

@app.route("/5")
def page_5():
    return send_from_directory(PAGES_DIR, "5.html")

@app.route("/6")
def page_6():
    return send_from_directory(PAGES_DIR, "6.html")


@app.route("/7")
def page_7():
    return send_from_directory(PAGES_DIR, "7.html")


@app.route("/8")
def page_8():
    return send_from_directory(PAGES_DIR, "8.html")

@app.route("/9")
def page_9():
    return send_from_directory(PAGES_DIR, "9.html")


@app.route("/10")
def page_10():
    return send_from_directory(PAGES_DIR, "10.html")


@app.route("/11")
def page_11():
    return send_from_directory(PAGES_DIR, "11.html")





# Pages (HTML inside pages folder)
@app.route("/pages/<path:filename>")
def pages(filename):
    return send_from_directory(PAGES_DIR, filename)

# CSS files
@app.route("/styles/<path:filename>")
def styles(filename):
    return send_from_directory(STYLES_DIR, filename)

# Images
@app.route("/images/<path:filename>")
def images(filename):
    return send_from_directory(IMAGES_DIR, filename)

if __name__ == "__main__":
    app.run(debug=True)
