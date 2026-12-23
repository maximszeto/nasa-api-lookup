import requests
# import the module to be able to retrieve api's

nasa_apod_URL = "https://science.nasa.gov/wp-json/wp/v2/apod-basic"

response = requests.get(nasa_apod_URL).json()

currentAPODDate = response[0]["date"]
currentAPODTitle = response[0]["title"]
currentAPODimage = response[0]["hdurl"]
currentAPODid = str(response[0]["post_id"])

def searchApod(term):
    search_request = "https://images-api.nasa.gov/search?q=" 
    search_request += term 
    search_response = requests.get(search_request).json()
    return search_response 

print(currentAPODDate + "\n" + currentAPODimage + "\n" + currentAPODTitle)





















