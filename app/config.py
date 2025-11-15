import os

APIKEY = os.getenv("API_KEY")

API_URL = "https://router.huggingface.co/v1/chat/completions"

headers = {
    "Authorization": f"Bearer {APIKEY}"
}