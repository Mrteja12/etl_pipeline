
import requests
import json

def fetch_api_data():
    api_url = "https://jsonplaceholder.typicode.com/posts"  
    response = requests.get(api_url)
    data = response.json()

    file_path = "/tmp/api_data.json"
    with open(file_path, "w") as f:
        json.dump(data, f)

    return file_path
