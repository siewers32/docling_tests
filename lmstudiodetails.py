import requests
import json

def get_lmstudio_model_details():
    try:
        response = requests.get("http://localhost:1234/v1/models")
        if response.status_code == 200:
            models = response.json().get("data", [])
            print(json.dumps(models, indent=2))
        else:
            print("Server bereikbaar, maar gaf geen model info.")
    except Exception as e:
        print(f"Fout: {e}")

get_lmstudio_model_details()