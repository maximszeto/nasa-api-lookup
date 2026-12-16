import requests
# import the module to be able to retrieve api's

nasa_apod_URL = "https://science.nasa.gov/wp-json/wp/v2/apod-basic"

response = requests.get(nasa_apod_URL)

print(response.status_code)




















