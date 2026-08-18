from modules.persona import generate_personas
from modules.journey import generate_journey
from modules.user_flow import generate_user_flow
from modules.screen_generator import generate_screens


# ==================================================
# PRODUCT IDEA
# ==================================================

idea = "Smart parking app for university students"


# ==================================================
# PERSONAS
# ==================================================

print("Generating personas...")

personas = generate_personas(idea)


# ==================================================
# USER JOURNEY
# ==================================================

print("Generating user journey...")

journey = generate_journey(
    idea,
    personas
)


# ==================================================
# USER FLOW
# ==================================================

print("Generating user flow...")

user_flow = generate_user_flow(
    idea,
    personas,
    journey
)


# ==================================================
# SCREEN GENERATOR
# ==================================================

print("Generating screens...")

screens = generate_screens(
    idea,
    personas,
    journey,
    user_flow
)


# ==================================================
# RESULTS
# ==================================================

print("\nSCREEN GENERATOR RESULT")
print("=" * 60)

print(
    "Product:",
    screens["product_name"]
)

print(
    "Screen count:",
    screens["screen_count"]
)

print(
    "Python type:",
    type(screens)
)


# ==================================================
# SCREEN DETAILS
# ==================================================

print("\nSCREENS")
print("=" * 60)

for screen in screens["screens"]:

    print(
        f'\n{screen["screen_id"]}'
    )

    print(
        f'Name: {screen["screen_name"]}'
    )

    print(
        f'Purpose: {screen["purpose"]}'
    )

    print(
        f'Layout: {screen["layout"]}'
    )

    print("Components:")

    for component in screen["components"]:

        print(
            f'  - {component["name"]} '
            f'({component["type"]})'
        )

    print(
        f'Primary action: '
        f'{screen["primary_action"]["label"]}'
    )


# ==================================================
# VALIDATION
# ==================================================

print("\nVALIDATION")
print("=" * 60)

assert isinstance(screens, dict)

assert "product_name" in screens

assert "screen_count" in screens

assert "screens" in screens

assert len(screens["screens"]) > 0

for screen in screens["screens"]:

    assert "screen_id" in screen

    assert "screen_name" in screen

    assert "purpose" in screen

    assert "user_goal" in screen

    assert "layout" in screen

    assert "components" in screen

    assert "primary_action" in screen

    assert "secondary_actions" in screen

    assert "navigation" in screen

    assert "states" in screen


print(
    "Screen generator validation: PASSED"
)