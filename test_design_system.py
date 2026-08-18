from modules.persona import generate_personas
from modules.journey import generate_journey
from modules.user_flow import generate_user_flow
from modules.screen_generator import generate_screens
from modules.design_system import generate_design_system

idea = "Smart parking app for university students"


# ==================================================
# PERSONAS
# ==================================================

print("Generating personas...")

personas = generate_personas(idea)


# ==================================================
# JOURNEY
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
# SCREENS
# ==================================================

print("Generating screens...")

screens = generate_screens(
    idea,
    personas,
    journey,
    user_flow
)


# ==================================================
# DESIGN SYSTEM
# ==================================================

print("Generating design system...")

design_system = generate_design_system(
    idea,
    personas,
    screens
)


# ==================================================
# RESULTS
# ==================================================

print("\nDESIGN SYSTEM RESULT")
print("=" * 60)


print("\nPRODUCT STYLE")
print("-" * 60)

print(
    design_system["product_style"]
)


print("\nCOLORS")
print("-" * 60)

for name, value in design_system["colors"].items():

    print(
        f"{name}: {value}"
    )


print("\nTYPOGRAPHY")
print("-" * 60)

for name, value in design_system["typography"].items():

    print(
        f"{name}: {value}"
    )


print("\nSPACING")
print("-" * 60)

for name, value in design_system["spacing"].items():

    print(
        f"{name}: {value}"
    )


print("\nBORDER RADIUS")
print("-" * 60)

for name, value in design_system["border_radius"].items():

    print(
        f"{name}: {value}"
    )


print("\nCOMPONENTS")
print("-" * 60)

for name, value in design_system["components"].items():

    print(
        f"{name}:"
    )

    print(
        f"  {value}"
    )


print("\nICONS")
print("-" * 60)

print(
    design_system["icons"]
)


print("\nACCESSIBILITY")
print("-" * 60)

print(
    design_system["accessibility"]
)


# ==================================================
# VALIDATION
# ==================================================

print("\nVALIDATION")
print("=" * 60)


assert isinstance(
    design_system,
    dict
)


required_sections = [
    "product_style",
    "colors",
    "typography",
    "spacing",
    "border_radius",
    "components",
    "icons",
    "accessibility"
]


for section in required_sections:

    assert section in design_system


required_colors = [
    "primary",
    "secondary",
    "background",
    "surface",
    "text",
    "text_secondary",
    "border",
    "success",
    "warning",
    "error"
]


for color in required_colors:

    assert color in design_system["colors"]


assert len(
    design_system["product_style"]["name"]
) > 0


assert len(
    design_system["product_style"]["description"]
) > 0


print(
    "Design system validation: PASSED"
)