import google.generativeai as genai

# Replace with your API KEY 2
genai.configure(api_key="AIzaSyBDPJXi3djmtSz-sFqZ-slBThPBv4rutmM")

# List available models
models = genai.list_models()
for m in models:
    print(m.name, "-", m.description)

