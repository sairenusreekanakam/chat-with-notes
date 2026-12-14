from getpass import getpass
from google import genai
from google.genai import types
from google.colab import files

client = genai.Client(api_key=getpass("Paste your Gemini API key: "))

print("Upload a PDF")
uploaded = files.upload()
pdf = types.Part.from_bytes(data=next(iter(uploaded.values())),
                            mime_type="application/pdf")

while True:
    question = input("Question (quit to stop): ")
    if question == "quit":
        break
    response = client.models.generate_content(
        model="gemini-3.8-flash",
        contents=[pdf, "Answer only from this PDF. If the answer is not there, "
                       "say you don't know.\nQuestion: " + question],
    )
    print(response.text)
