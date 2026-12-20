from flask import Flask, render_template, request
import api_fetcher

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    image = api_fetcher.currentAPODimage
    title = api_fetcher.currentAPODTitle
    date = api_fetcher.currentAPODDate
    return render_template("home.html", apodImage=image, apodTitle=title, apodDate=date)

@app.route("/favorites", methods=["GET", "POST"])
def favorites():
    return render_template("favorites.html")

if __name__ == "__main__":
    app.run(debug=True)