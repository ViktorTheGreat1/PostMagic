import requests
from config import API_Token
api_url = "https://api-inference.huggingface.co/models/j-hartmann/emotion-english-distilroberta-base"
headers = {
    "Authorization": f"Bearer {API_Token}"
}
text = "I love this movie! It was fantastic."

#Send POST request to Hugging Face API
response = requests.post(api_url, headers=headers, json={"inputs": text})
if response.status_code == 200:
    result = response.json()
    print(f"Sentiment: {result[0][0]['label']} with confidence {result[0][0]['score']}")
else:
    print(f"Error: {response.status_code}")