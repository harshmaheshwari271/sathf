import requests 

#Hugging Face API URL  for sentiment analysis 
api_url="https://api-interence.huggingface.co/models/distilbert-base-uncased"

#Replace with your Hugging Face API token 
headers= {
    "Authorization": "Bearer your "
}   

# Sample text for sentiment anaysis 
text= "I love this movie! IT WAS FANTASTIC."

#Send POST request to the Hugging Face API 
response = requests.post(api_url,header=headers, json={"inputs": text})

if response.satus_code == 200:
    #Parse the response JSON 
    result= response.json()
    print(f"Sentiment: {result[0]['label']} with confidence score: {result[0]['score']} ")
else:
    print(f"Error: {response.status_code}")
