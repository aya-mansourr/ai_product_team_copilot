from modules.persona import generate_personas
from modules.journey import generate_journey


idea = "Smart parking app for university students"

personas = generate_personas(idea)

journey = generate_journey(
    idea,
    personas
)

print("Type:", type(journey))
print("Number of stages:", len(journey["stages"]))

for stage in journey["stages"]:
    print(
        stage["stage"],
        "→",
        stage["user_goal"]
    )