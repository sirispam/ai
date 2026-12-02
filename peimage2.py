from google import genai
from PIL import Image

client = genai.Client(api_key="YOUR_API_KEY")

img = Image.open("image.jpg")

prompt = """
Analyse the image. Identify objects, describe the surroundings and provide a short summary.
"""

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=[prompt, img]
)

print(response.text)