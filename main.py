from google import genai

client = genai.Client(
    api_key="AIzaSyA8oGcrWNHTQhVBOWuC0aPurAWCs7EXyEQ"
)

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents="What is Data Engineering?"
)

print(response.text)