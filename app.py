from flask import Flask, render_template
import api_fetcher

app = Flask(__name__)

@app.route("/")
def home():
    image = api_fetcher.currentAPODimage
    title = api_fetcher.currentAPODTitle
    date = api_fetcher.currentAPODDate
    return render_template("home.html", apodImage=image, apodTitle=title, apodDate=date)

if __name__ == "__main__":
    app.run(debug=True)