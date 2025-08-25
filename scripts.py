import requests
import os


IS_API = True
if os.path.exists("api.txt"):
    with open("api.txt", "r") as f:
        API_KEY = f.readlines()[0]
else:
    IS_API = False

if IS_API:
    URL = f"https://api.nasa.gov/planetary/apod?&api_key={API_KEY}"

    RESPONSE = requests.get(URL)
    RESPONSE_JSON = RESPONSE.json()
else:
    RESPONSE_JSON = None


def get_image(response=RESPONSE_JSON, path="image.png"):
    if IS_API:
        image = requests.get(response["hdurl"])
        with open(path, "wb") as img:
            img.write(image.content)


def get_title_desc(response=RESPONSE_JSON):
    if IS_API:
        return response["title"], response["explanation"]
    else:
        message = """There is no api.txt file in your directory. Please create it and paste the NASA's APOD
        API key. Your API should be in the first line of the file."""
        return "No API file", message
