import google.generativeai as genai

genai.configure(api_key="TU_API_KEY_AQUI")

model = genai.GenerativeModel("gemini-pro")
response = model.generate_content("Dime un chiste corto")
print(response.text)
