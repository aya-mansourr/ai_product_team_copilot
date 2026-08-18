from modules.persona import generate_personas
from modules.journey import generate_journey
from modules.user_flow import generate_user_flow
from modules.screen_generator import generate_screens
from modules.design_system import generate_design_system
from modules.pptx_export import generate_pptx


idea = "Smart parking app for university students"


print("Generating personas...")

personas = generate_personas(idea)


print("Generating user journey...")

journey = generate_journey(
    idea,
    personas
)


print("Generating user flow...")

user_flow = generate_user_flow(
    idea,
    personas,
    journey
)


print("Generating screens...")

screens = generate_screens(
    idea,
    personas,
    journey,
    user_flow
)


print("Generating design system...")

design_system = generate_design_system(
    idea,
    personas,
    screens
)


print("Generating PowerPoint...")

pptx_data = generate_pptx(
    idea=idea,
    personas=personas,
    journey=journey,
    user_flow=user_flow,
    screens=screens,
    design_system=design_system,
)


with open(
    "product_blueprint_test.pptx",
    "wb"
) as file:

    file.write(pptx_data)


print()
print("=" * 60)
print("PPTX EXPORT SUCCESS")
print("=" * 60)

print(
    "File: product_blueprint_test.pptx"
)

print(
    "Size:",
    len(pptx_data),
    "bytes"
)

assert len(pptx_data) > 0

print("Validation: PASSED")