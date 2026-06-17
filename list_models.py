from google import genai
import config

client = genai.Client(api_key=config.API_KEY)
for model in client.models.list():
    print(model.name)
