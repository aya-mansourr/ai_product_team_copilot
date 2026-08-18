from modules.persona import generate_personas
from modules.journey import generate_journey
from modules.user_flow import generate_user_flow
from modules.screen_generator import generate_screens
from modules.design_system import generate_design_system
from modules.pdf_export import generate_pdf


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


print("Generating PDF...")


pdf_data = generate_pdf(
    idea=idea,
    personas=personas,
    journey=journey,
    user_flow=user_flow,
    screens=screens,
    design_system=design_system
)


output_file = "product_blueprint_test.pdf"


with open(output_file, "wb") as file:

    file.write(pdf_data)


print()
print("=" * 60)
print("PDF GENERATION SUCCESSFUL")
print("=" * 60)
print(f"File: {output_file}")
print(f"Size: {len(pdf_data)} bytes")