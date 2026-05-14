import google.generativeai as genai

genai.configure(api_key="AIzaSyBDPJXi3djmtSz-sFqZ-slBThPBv4rutmM")

# Use a valid model from the list
model = genai.GenerativeModel("gemini-2.5-pro")

# Test generating content
response = model.generate_content("Hello Gemini API")
print(response.text)

