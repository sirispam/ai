from IPython.display import Image, display

display(Image(filename="image.jpg"))

prompt = """
You are an expert image analyst.
Analyse the given image and provide:
1. Objects present in the image
2. Description of surroundings
3. Main activity taking place
4. A short summary
"""

print(prompt)