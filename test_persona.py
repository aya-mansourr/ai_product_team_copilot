from modules.persona import generate_personas


idea = "Smart parking app for university students"

result = generate_personas(idea)

print(type(result))
print(result)