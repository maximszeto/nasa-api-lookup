from flask import Flask, render_template, request
import api_fetcher
import json
from data import database

app = Flask(__name__)

listOfAPODs = []

@app.route("/", methods=["GET", "POST"])
def home():
    
    image = api_fetcher.currentAPODimage
    title = api_fetcher.currentAPODTitle
    date = api_fetcher.currentAPODDate
    theID = api_fetcher.currentAPODid

    listOfAPODs = database.read()

    if request.method == "POST" and request.form.get("favorites-button") == "favorites":
        listOfAPODs.append({"id": theID, "date": date, "title": title, "image": image})
        database.write(listOfAPODs)
    return render_template("home.html", apodImage=image, apodTitle=title, apodDate=date)

@app.route("/favorites", methods=["GET", "POST"])
def favorites():
    data = database.read()
    if request.method == "POST" and request.form.get("delete-entry") is not None: 
        id_to_delete = str(request.form.get("delete-entry"))
        #data = [entry for entry in data if entry.get("id") != id_delete]
        new_data = []
        for entry in data:
            if entry.get("id") != id_to_delete:
                new_data.append(entry)

        data = new_data
        database.write(data)
        return render_template("favorites.html", data=data)
    
    if data == []:
        return render_template("favorites.html")
    else: 
        return render_template("favorites.html", data=data)

    return render_template("favorites.html")


@app.route("/search", methods=["GET", "POST"])
def search():

    data = database.read()
    
    if request.method == "POST" and request.form.get("search-box") is not None:
        entry = request.form.get("search-box")
        print(entry)
        search_result = api_fetcher.searchApod(entry)
        
        items = search_result["collection"]["items"]

        return render_template("search.html", data=items)


    if request.method == "POST" and request.form.get("add") is not None:
        data.append({"id":request.form.get("add"), "date": request.form.get("date"), "title": request.form.get("title"), "image": request.form.get("image")})

        database.write(data)


    return render_template("search.html") 


if __name__ == "__main__":
    app.run(debug=True)