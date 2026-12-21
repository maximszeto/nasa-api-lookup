import requests
# import the module to be able to retrieve api's

nasa_apod_URL = "https://science.nasa.gov/wp-json/wp/v2/apod-basic"

response = requests.get(nasa_apod_URL).json()

currentAPODDate = response[0]["date"]
currentAPODTitle = response[0]["title"]
currentAPODimage = response[0]["hdurl"]
currentAPODid = response[0]["post_id"]

print(currentAPODDate + "\n" + currentAPODimage + "\n" + currentAPODTitle)





















