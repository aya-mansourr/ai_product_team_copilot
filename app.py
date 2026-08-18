import streamlit as st

from modules.persona import generate_personas
from modules.journey import generate_journey
from modules.user_flow import generate_user_flow
from modules.screen_generator import generate_screens
from modules.design_system import generate_design_system
from modules.ui_preview import render_ui_preview
from modules.pdf_export import generate_pdf
from modules.pptx_export import generate_pptx
# ============================================================
# PAGE CONFIG
# ============================================================

st.set_page_config(
    page_title="AI Product Team Copilot",
    page_icon="🚀",
    layout="wide"
)


# ============================================================
# SESSION STATE
# ============================================================

if "personas" not in st.session_state:
    st.session_state.personas = None

if "journey" not in st.session_state:
    st.session_state.journey = None

if "user_flow" not in st.session_state:
    st.session_state.user_flow = None

if "screens" not in st.session_state:
    st.session_state.screens = None

if "design_system" not in st.session_state:
    st.session_state.design_system = None

if "last_idea" not in st.session_state:
    st.session_state.last_idea = ""

if "pdf_data" not in st.session_state:
    st.session_state.pdf_data = None

if "pptx_data" not in st.session_state:
    st.session_state.pptx_data = None
# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

with st.sidebar:

    st.header("📁 Project")

    if st.button("🔄 Start New Project"):

        st.session_state.personas = None
        st.session_state.journey = None
        st.session_state.user_flow = None
        st.session_state.screens = None
        st.session_state.design_system = None
        st.session_state.pdf_data = None
        st.session_state.pptx_data = None

        st.rerun()    
# ============================================================
# CUSTOM CSS
# ============================================================

st.markdown(
    """
    <style>

    .main-title {
        font-size: 42px;
        font-weight: 700;
        margin-bottom: 5px;
    }

    .subtitle {
        font-size: 18px;
        color: #666666;
        margin-bottom: 25px;
    }

    .section-title {
        font-size: 28px;
        font-weight: 600;
        margin-top: 10px;
    }

    .status-box {
        padding: 15px;
        border-radius: 10px;
        border: 1px solid #dddddd;
        margin-bottom: 10px;
    }

    .color-box {
        padding: 20px;
        border-radius: 10px;
        color: white;
        text-align: center;
        font-weight: bold;
        margin-bottom: 10px;
    }

    </style>
    """,
    unsafe_allow_html=True
)


# ============================================================
# HEADER
# ============================================================

st.markdown(
    '<div class="main-title">🚀 AI Product Team Copilot</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Transform a simple product idea into a complete product blueprint.'
    '</div>',
    unsafe_allow_html=True
)


# ============================================================
# PRODUCT IDEA INPUT
# ============================================================

st.markdown("### 💡 Product Idea")

idea = st.text_area(
    "Describe your product idea",
    placeholder=(
        "Example: Smart parking app for university students"
    ),
    height=130,
    label_visibility="collapsed"
)

st.markdown("### 🚀 Generate Product Blueprint")

if idea != st.session_state.last_idea:

    st.session_state.personas = None
    st.session_state.journey = None
    st.session_state.user_flow = None
    st.session_state.screens = None
    st.session_state.design_system = None

    st.session_state.last_idea = idea
if st.button(
    "Generate Full Blueprint",
    type="primary",
    use_container_width=True
):

    if not idea.strip():

        st.warning("Please enter a product idea first.")

    else:

        try:

            with st.status(
                "Generating your product blueprint...",
                expanded=True
            ) as status:

                st.write("👤 Generating personas...")

                st.session_state.personas = generate_personas(
                    idea
                )

                st.write("🗺️ Generating user journey...")

                st.session_state.journey = generate_journey(
                    idea,
                    st.session_state.personas
                )

                st.write("🔀 Generating user flow...")

                st.session_state.user_flow = generate_user_flow(
                    idea,
                    st.session_state.personas,
                    st.session_state.journey
                )

                st.write("📱 Generating screens...")

                st.session_state.screens = generate_screens(
                    idea,
                    st.session_state.personas,
                    st.session_state.journey,
                    st.session_state.user_flow
                )

                st.write("🎨 Generating design system...")

                st.session_state.design_system = generate_design_system(
                    idea,
                    st.session_state.personas,
                    st.session_state.screens
                )

                status.update(
                    label="Blueprint generated successfully!",
                    state="complete"
                )

        except Exception as e:

            st.error(
                f"Blueprint generation failed: {e}"
            )

st.divider()

st.subheader("📄 Export Product Blueprint")

if (
    st.session_state.personas
    and st.session_state.journey
    and st.session_state.user_flow
    and st.session_state.screens
    and st.session_state.design_system
):

    if st.button(
        "Generate PDF",
        type="primary"
    ):

        with st.spinner(
            "Creating your product blueprint PDF..."
        ):

            try:

                pdf_data = generate_pdf(
                    idea=idea,
                    personas=st.session_state.personas,
                    journey=st.session_state.journey,
                    user_flow=st.session_state.user_flow,
                    screens=st.session_state.screens,
                    design_system=st.session_state.design_system,
                )

                st.session_state.pdf_data = pdf_data

                st.success(
                    "PDF generated successfully!"
                )

            except Exception as e:

                st.error(
                    f"PDF generation failed: {e}"
                )


if st.session_state.get("pdf_data"):

    st.download_button(
        label="⬇️ Download Product Blueprint PDF",
        data=st.session_state.pdf_data,
        file_name="product_blueprint.pdf",
        mime="application/pdf",
    )

# ==================================================
# POWERPOINT EXPORT
# ==================================================

st.divider()

st.subheader("📊 PowerPoint Export")

if (
    st.session_state.personas
    and st.session_state.journey
    and st.session_state.user_flow
    and st.session_state.screens
    and st.session_state.design_system
):

    if st.button(
        "Generate PowerPoint",
        type="primary"
    ):

        with st.spinner(
            "Creating PowerPoint presentation..."
        ):

            try:

                pptx_data = generate_pptx(
                    idea=idea,
                    personas=st.session_state.personas,
                    journey=st.session_state.journey,
                    user_flow=st.session_state.user_flow,
                    screens=st.session_state.screens,
                    design_system=st.session_state.design_system,
                )

                st.session_state.pptx_data = pptx_data

                st.success(
                    "PowerPoint generated successfully!"
                )

            except Exception as e:

                st.error(
                    f"PowerPoint generation failed: {e}"
                )

    if st.session_state.pptx_data:

        st.download_button(
            label="⬇️ Download PowerPoint",
            data=st.session_state.pptx_data,
            file_name="product_blueprint.pptx",
            mime=(
                "application/vnd.openxmlformats-officedocument."
                "presentationml.presentation"
            ),
        )

else:

    st.info(
        "Generate the complete product blueprint "
        "before creating a PowerPoint."
    )    
# ============================================================
# GENERATION STATUS
# ============================================================

st.markdown("### 📊 Blueprint Status")

status_col1, status_col2, status_col3, status_col4, status_col5 = (
    st.columns(5)
)

with status_col1:

    if st.session_state.personas:
        st.success("✓ Personas")
    else:
        st.info("○ Personas")

with status_col2:

    if st.session_state.journey:
        st.success("✓ Journey")
    else:
        st.info("○ Journey")

with status_col3:

    if st.session_state.user_flow:
        st.success("✓ User Flow")
    else:
        st.info("○ User Flow")

with status_col4:

    if st.session_state.screens:
        st.success("✓ Screens")
    else:
        st.info("○ Screens")

with status_col5:

    if st.session_state.design_system:
        st.success("✓ Design System")
    else:
        st.info("○ Design System")


st.divider()


# ============================================================
# MAIN TABS
# ============================================================

ux_tab, ui_tab, technical_tab, startup_tab = st.tabs(
    [
        "👤 UX",
        "🎨 UI",
        "⚙️ Technical",
        "🚀 Startup"
    ]
)


# ============================================================
# ============================================================
# UX TAB
# ============================================================
# ============================================================

with ux_tab:

    st.markdown(
        '<div class="section-title">👤 UX Design</div>',
        unsafe_allow_html=True
    )

    st.write(
        "Generate users, journeys, and user flows from your product idea."
    )

    # ========================================================
    # PERSONAS
    # ========================================================

    st.markdown("## 👤 User Personas")

    if st.button(
        "Generate Personas",
        key="generate_personas_button",
        type="primary"
    ):

        if not idea.strip():

            st.warning(
                "Please enter a product idea first."
            )

        else:

            with st.spinner(
                "AI is researching your users..."
            ):

                try:

                    result = generate_personas(idea)

                    st.session_state.personas = result

                    st.success(
                        "Personas generated successfully!"
                    )

                except Exception as e:

                    st.error(
                        f"Something went wrong: {e}"
                    )

    # ========================================================
    # DISPLAY PERSONAS
    # ========================================================

    if st.session_state.personas:

        result = st.session_state.personas

        for persona in result["personas"]:

            with st.expander(
                f"👤 {persona['name']}",
                expanded=True
            ):

                col1, col2 = st.columns(2)

                # ------------------------------------------------
                # LEFT
                # ------------------------------------------------

                with col1:

                    st.write(
                        "**Age:**",
                        persona["age"]
                    )

                    st.write(
                        "**Occupation:**",
                        persona["occupation"]
                    )

                    st.write(
                        "**Background:**",
                        persona["background"]
                    )

                    st.write(
                        "**Technology Usage:**"
                    )

                    st.write(
                        persona["technology_usage"]
                    )

                # ------------------------------------------------
                # RIGHT
                # ------------------------------------------------

                with col2:

                    st.write("**Goals**")

                    for item in persona["goals"]:

                        st.write(
                            "•",
                            item
                        )

                    st.write("**Pain Points**")

                    for item in persona["pain_points"]:

                        st.write(
                            "•",
                            item
                        )

                    st.write("**Motivations**")

                    for item in persona["motivations"]:

                        st.write(
                            "•",
                            item
                        )

                    st.write("**Needs**")

                    for item in persona["needs"]:

                        st.write(
                            "•",
                            item
                        )


    st.divider()


    # ========================================================
    # USER JOURNEY
    # ========================================================

    st.markdown("## 🗺️ User Journey")

    if st.button(
        "Generate User Journey",
        key="generate_journey_button"
    ):

        if not idea.strip():

            st.warning(
                "Please enter a product idea first."
            )

        elif st.session_state.personas is None:

            st.warning(
                "Generate personas first."
            )

        else:

            with st.spinner(
                "AI is mapping the user journey..."
            ):

                try:

                    journey = generate_journey(
                        idea,
                        st.session_state.personas
                    )

                    st.session_state.journey = journey

                    st.success(
                        "User journey generated successfully!"
                    )

                except Exception as e:

                    st.error(
                        f"Something went wrong: {e}"
                    )


    # ========================================================
    # DISPLAY JOURNEY
    # ========================================================

    if st.session_state.journey:

        journey = st.session_state.journey

        st.write(
            "**Primary User:**",
            journey["primary_user"]
        )

        st.write(
            "**Journey Goal:**",
            journey["journey_goal"]
        )

        st.divider()

        for stage in journey["stages"]:

            st.markdown(
                f"### {stage['stage']}"
            )

            col1, col2 = st.columns(2)

            # ------------------------------------------------
            # LEFT
            # ------------------------------------------------

            with col1:

                st.markdown(
                    "#### 🎯 User Goal"
                )

                st.write(
                    stage["user_goal"]
                )

                st.markdown(
                    "#### 👤 User Actions"
                )

                for action in stage["user_actions"]:

                    st.write(
                        "•",
                        action
                    )

                st.markdown(
                    "#### 📱 Touchpoints"
                )

                for touchpoint in stage["touchpoints"]:

                    st.write(
                        "•",
                        touchpoint
                    )

            # ------------------------------------------------
            # RIGHT
            # ------------------------------------------------

            with col2:

                st.markdown(
                    "#### 💭 User Thoughts"
                )

                for thought in stage["user_thoughts"]:

                    st.write(
                        "•",
                        thought
                    )

                st.markdown(
                    "#### 😊 Emotions"
                )

                for emotion in stage["emotions"]:

                    st.write(
                        "•",
                        emotion
                    )

                st.markdown(
                    "#### ⚠️ Pain Points"
                )

                for pain in stage["pain_points"]:

                    st.write(
                        "•",
                        pain
                    )

            st.markdown(
                "#### 💡 Opportunities"
            )

            for opportunity in stage["opportunities"]:

                st.write(
                    "•",
                    opportunity
                )

            st.divider()


        # ====================================================
        # OVERALL INSIGHTS
        # ====================================================

        st.markdown("### 📊 Overall Journey Insights")

        col1, col2 = st.columns(2)

        with col1:

            st.markdown(
                "#### ⚠️ Overall Pain Points"
            )

            for pain in journey["overall_pain_points"]:

                st.write(
                    "•",
                    pain
                )

        with col2:

            st.markdown(
                "#### 💡 Overall Opportunities"
            )

            for opportunity in journey["overall_opportunities"]:

                st.write(
                    "•",
                    opportunity
                )


    st.divider()


    # ========================================================
    # USER FLOW
    # ========================================================

    st.markdown("## 🔀 User Flow")

    if st.button(
        "Generate User Flow",
        key="generate_user_flow_button"
    ):

        if not idea.strip():

            st.warning(
                "Please enter a product idea first."
            )

        elif st.session_state.personas is None:

            st.warning(
                "Generate personas first."
            )

        elif st.session_state.journey is None:

            st.warning(
                "Generate the user journey first."
            )

        else:

            with st.spinner(
                "AI is designing the user flow..."
            ):

                try:

                    flow = generate_user_flow(
                        idea,
                        st.session_state.personas,
                        st.session_state.journey
                    )

                    st.session_state.user_flow = flow

                    st.success(
                        "User flow generated successfully!"
                    )

                except Exception as e:

                    st.error(
                        f"Something went wrong: {e}"
                    )


    # ========================================================
    # DISPLAY USER FLOW
    # ========================================================

    if st.session_state.user_flow:

        flow = st.session_state.user_flow

        st.write(
            "**Flow:**",
            flow["flow_name"]
        )

        st.write(
            "**Main Goal:**",
            flow["main_goal"]
        )

        col1, col2 = st.columns(2)

        with col1:

            st.write(
                "**Start:**",
                flow["start_point"]
            )

        with col2:

            st.write(
                "**End:**",
                flow["end_point"]
            )

        st.divider()

        # ----------------------------------------------------
        # STEPS
        # ----------------------------------------------------

        st.markdown("### 📱 Flow Steps")

        for step in flow["steps"]:

            with st.expander(
                f"{step['step']}. {step['screen']}",
                expanded=False
            ):

                col1, col2 = st.columns(2)

                with col1:

                    st.write(
                        "**Purpose:**"
                    )

                    st.write(
                        step["purpose"]
                    )

                    st.write(
                        "**User Action:**"
                    )

                    st.write(
                        step["user_action"]
                    )

                with col2:

                    st.write(
                        "**System Response:**"
                    )

                    st.write(
                        step["system_response"]
                    )

                    st.write(
                        "**Next Screen:**"
                    )

                    st.write(
                        f"➡️ {step['next_screen']}"
                    )


        # ----------------------------------------------------
        # ALTERNATIVE PATHS
        # ----------------------------------------------------

        st.markdown(
            "### 🔀 Alternative Paths"
        )

        for path in flow["alternative_paths"]:

            with st.expander(
                path["condition"]
            ):

                st.write(
                    "**Screen:**",
                    path["screen"]
                )

                st.write(
                    "**Action:**",
                    path["action"]
                )

                st.write(
                    "**Result:**",
                    path["result"]
                )


        # ----------------------------------------------------
        # ERROR STATES
        # ----------------------------------------------------

        st.markdown(
            "### ⚠️ Error States"
        )

        for error in flow["error_states"]:

            with st.expander(
                error["error"]
            ):

                st.write(
                    "**Screen:**",
                    error["screen"]
                )

                st.write(
                    "**User Action:**",
                    error["user_action"]
                )

                st.write(
                    "**System Response:**",
                    error["system_response"]
                )


# ============================================================
# ============================================================
# UI TAB
# ============================================================
# ============================================================

with ui_tab:

    st.markdown(
        '<div class="section-title">🎨 UI Design</div>',
        unsafe_allow_html=True
    )

    st.write(
        "Generate product screens, design systems, and wireframe-ready UI specifications."
    )


    # ========================================================
    # SCREEN GENERATOR
    # ========================================================

    st.markdown("## 📱 Screen Generator")

    if st.button(
        "Generate Screens",
        key="generate_screens_button"
    ):

        if not idea.strip():

            st.warning(
                "Please enter a product idea first."
            )

        elif st.session_state.personas is None:

            st.warning(
                "Generate personas first."
            )

        elif st.session_state.journey is None:

            st.warning(
                "Generate the user journey first."
            )

        elif st.session_state.user_flow is None:

            st.warning(
                "Generate the user flow first."
            )

        else:

            with st.spinner(
                "AI is designing your product screens..."
            ):

                try:

                    screens = generate_screens(
                        idea,
                        st.session_state.personas,
                        st.session_state.journey,
                        st.session_state.user_flow
                    )

                    st.session_state.screens = screens

                    st.success(
                        "Screens generated successfully!"
                    )

                except Exception as e:

                    st.error(
                        f"Something went wrong: {e}"
                    )


    # ========================================================
    # DISPLAY SCREENS
    # ========================================================

    if st.session_state.screens:

        screens = st.session_state.screens

        st.markdown(
            "### 📱 Generated Screens"
        )

        st.write(
            "**Product:**",
            screens["product_name"]
        )

        st.write(
            "**Screen Count:**",
            screens["screen_count"]
        )

        st.divider()

        for screen in screens["screens"]:

            with st.expander(
                f"{screen['screen_id']} — "
                f"{screen['screen_name']}",
                expanded=False
            ):

                st.write(
                    "**Purpose:**",
                    screen["purpose"]
                )

                st.write(
                    "**Layout:**",
                    screen["layout"]
                )

                st.markdown(
                    "#### 🧩 Components"
                )

                for component in screen["components"]:

                    st.write(
                        f"• {component['name']} "
                        f"({component['type']})"
                    )

                st.markdown(
                    "#### 🎯 Primary Action"
                )

                st.write(
                    screen["primary_action"]["label"]
                )


    st.divider()


    # ========================================================
    # DESIGN SYSTEM
    # ========================================================

    st.markdown(
        "## 🎨 Design System"
    )

    if st.button(
        "Generate UI Design System",
        key="generate_design_system_button"
    ):

        if not idea.strip():

            st.warning(
                "Please enter a product idea first."
            )

        elif st.session_state.personas is None:

            st.warning(
                "Generate personas first."
            )

        elif st.session_state.screens is None:

            st.warning(
                "Generate screens first."
            )

        else:

            with st.spinner(
                "AI is creating your design system..."
            ):

                try:

                    design_system = generate_design_system(
                        idea,
                        st.session_state.personas,
                        st.session_state.screens
                    )

                    st.session_state.design_system = design_system

                    st.success(
                        "Design system generated successfully!"
                    )

                except Exception as e:

                    st.error(
                        f"Something went wrong: {e}"
                    )


    # ========================================================
    # DISPLAY DESIGN SYSTEM
    # ========================================================

    if st.session_state.design_system:

        ds = st.session_state.design_system


        # ====================================================
        # PRODUCT STYLE
        # ====================================================

        st.markdown(
            "### ✨ Product Style"
        )

        style = ds["product_style"]

        st.write(
            "**Style:**",
            style["name"]
        )

        st.write(
            "**Description:**",
            style["description"]
        )

        st.write(
            "**Keywords:**",
            ", ".join(
                style["design_keywords"]
            )
        )


        # ====================================================
        # COLORS
        # ====================================================

        st.markdown(
            "### 🎨 Color Palette"
        )

        colors = ds["colors"]

        color_cols = st.columns(5)

        color_data = [
            ("Primary", colors["primary"]),
            ("Secondary", colors["secondary"]),
            ("Background", colors["background"]),
            ("Surface", colors["surface"]),
            ("Text", colors["text"])
        ]

        for column, (name, value) in zip(
            color_cols,
            color_data
        ):

            with column:

                st.write(
                    f"**{name}**"
                )

                st.code(
                    value
                )

                st.markdown(
                    f"""
                    <div
                        style="
                        background:{value};
                        height:50px;
                        border-radius:8px;
                        border:1px solid #cccccc;
                        "
                    ></div>
                    """,
                    unsafe_allow_html=True
                )


        # ====================================================
        # TYPOGRAPHY
        # ====================================================

        st.markdown(
            "### 🔤 Typography"
        )

        typography = ds["typography"]

        col1, col2, col3 = st.columns(3)

        with col1:

            st.write(
                "**Font Family**"
            )

            st.code(
                typography["font_family"]
            )

        with col2:

            st.write(
                "**Heading**"
            )

            st.write(
                f'{typography["heading_font_size"]} '
                f'/ '
                f'{typography["heading_weight"]}'
            )

        with col3:

            st.write(
                "**Body**"
            )

            st.write(
                f'{typography["body_font_size"]} '
                f'/ '
                f'{typography["body_weight"]}'
            )


        # ====================================================
        # SPACING
        # ====================================================

        st.markdown(
            "### 📐 Spacing"
        )

        st.json(
            ds["spacing"]
        )


        # ====================================================
        # BORDER RADIUS
        # ====================================================

        st.markdown(
            "### ⭕ Border Radius"
        )

        st.json(
            ds["border_radius"]
        )


        # ====================================================
        # COMPONENTS
        # ====================================================

        st.markdown(
            "### 🧩 Components"
        )

        components = ds["components"]

        for component_name, component in components.items():

            with st.expander(
                component_name.capitalize()
            ):

                st.json(
                    component
                )


        # ====================================================
        # ICONS
        # ====================================================

        st.markdown(
            "### 🔹 Icons"
        )

        st.json(
            ds["icons"]
        )


        # ====================================================
        # ACCESSIBILITY
        # ====================================================

        st.markdown(
            "### ♿ Accessibility"
        )

        st.json(
            ds["accessibility"]
        )


    # ========================================================
    # WIREFRAMES
    # ========================================================

    st.divider()

    st.markdown(
        "## 🖼️ UI Preview"
    )

    if (
        st.session_state.screens
        and st.session_state.design_system
    ):

        render_ui_preview(
            st.session_state.screens,
            st.session_state.design_system
        )

    else:

        st.info(
            "Generate Screens and Design System "
            "to preview the generated UI."
        )


# ============================================================
# ============================================================
# TECHNICAL TAB
# ============================================================
# ============================================================

with technical_tab:

    st.markdown(
        '<div class="section-title">⚙️ Technical Design</div>',
        unsafe_allow_html=True
    )

    st.write(
        "Technical architecture, database design, and API structure."
    )

    st.info(
        "Person 2's technical generators will be connected here."
    )

    st.markdown("### 🏗️ System Architecture")

    st.write(
        "Architecture diagram will appear here."
    )

    st.markdown("### 🗄️ Database Schema")

    st.write(
        "Database schema will appear here."
    )

    st.markdown("### 🔌 API Structure")

    st.write(
        "API endpoints will appear here."
    )


# ============================================================
# ============================================================
# STARTUP TAB
# ============================================================
# ============================================================

with startup_tab:

    st.markdown(
        '<div class="section-title">🚀 Startup Package</div>',
        unsafe_allow_html=True
    )

    st.write(
        "Turn your product blueprint into startup documentation."
    )

    st.info(
        "Startup generators will be connected in the next stage."
    )

    st.markdown("### 🎯 Problem Statement")

    st.write(
        "Generated startup problem statement will appear here."
    )

    st.markdown("### 💎 Value Proposition")

    st.write(
        "Generated value proposition will appear here."
    )

    st.markdown("### 🧩 MVP Features")

    st.write(
        "Generated MVP feature list will appear here."
    )

    st.markdown("### 🗺️ Future Roadmap")

    st.write(
        "Generated roadmap will appear here."
    )

    st.markdown("### 🎤 Pitch Deck")

    st.write(
        "Pitch deck outline will appear here."
    )


# ============================================================
# FOOTER
# ============================================================

st.divider()

st.caption(
    "AI Product Team Copilot • MVP"
)