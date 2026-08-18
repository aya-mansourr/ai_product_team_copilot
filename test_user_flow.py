from modules.persona import generate_personas
from modules.journey import generate_journey
from modules.user_flow import generate_user_flow


idea = "Smart parking app for university students"


print("Generating personas...")

personas = generate_personas(idea)


print("Generating user journey...")

journey = generate_journey(
    idea,
    personas
)


print("Generating user flow...")

flow = generate_user_flow(
    idea,
    personas,
    journey
)

print("\nTYPE:")
print(type(flow))

print("\nNUMBER OF STEPS:")
print(len(flow["steps"]))

print("\nUSER FLOW")
print("=" * 50)

print("Flow:", flow["flow_name"])
print("Goal:", flow["main_goal"])
print("Start:", flow["start_point"])
print("End:", flow["end_point"])


print("\nSTEPS")
print("=" * 50)

for step in flow["steps"]:

    print(
        f'{step["step"]}. '
        f'{step["screen"]} '
        f'→ {step["next_screen"]}'
    )


print("\nALTERNATIVE PATHS")
print("=" * 50)

for path in flow["alternative_paths"]:

    print(
        f'{path["condition"]} '
        f'→ {path["screen"]}'
    )


print("\nERROR STATES")
print("=" * 50)

for error in flow["error_states"]:

    print(
        f'{error["screen"]}: '
        f'{error["error"]}'
    )
