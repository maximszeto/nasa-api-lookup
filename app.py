from flask import Flask, render_template, request
import api_fetcher
from data import database

app = Flask(__name__)

listOfAPODs = []

@app.route("/", methods=["GET", "POST"])
def home():
    
    image = api_fetcher.currentAPODimage
    title = api_fetcher.currentAPODTitle
    date = api_fetcher.currentAPODDate

    listOfAPODs = database.read()

    if request.method == "POST" and request.form.get("favorites-button") == "favorites":
        listOfAPODs.append({"date": date, "title": title, "image": image })
        database.write(listOfAPODs)
    return render_template("home.html", apodImage=image, apodTitle=title, apodDate=date)

@app.route("/favorites", methods=["GET", "POST"])
def favorites():
    data = database.read()
    if data == []:
        return render_template("favorites.html")
    else: 
        return render_template("favorites.html", data=data)

    return render_template("favorites.html")
if __name__ == "__main__":
    app.run(debug=True)