how to store a apod to your favorites:
- user clicks save to favorites button in the home.html page
- then there is a post request sent to app.py
- we capture that post request and use the premade data for displaying it on the home page
- save those three variables to the data.json file by making a variable that has a list in it and putting each part of the data into a dictionary inside of a list
- write the data to the data.json file using database.write(list-with-dictionries)