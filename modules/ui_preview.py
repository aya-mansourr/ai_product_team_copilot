import streamlit as st


def get_color(design_system, key, default):
    """
    Safely get a color from the generated design system.
    """

    try:
        return design_system["colors"].get(key, default)

    except (KeyError, TypeError):

        return default


def get_spacing(design_system, key, default):
    """
    Safely get spacing values.
    """

    try:
        return design_system["spacing"].get(key, default)

    except (KeyError, TypeError):

        return default


def render_button(
    label,
    primary_color,
    text_color="#FFFFFF"
):
    """
    Render a UI button.
    """

    st.markdown(
        f"""
        <div style="
            background-color: {primary_color};
            color: {text_color};
            padding: 12px 20px;
            border-radius: 8px;
            text-align: center;
            font-weight: 600;
            margin-top: 10px;
            margin-bottom: 10px;
        ">
            {label}
        </div>
        """,
        unsafe_allow_html=True
    )


def render_component(
    component,
    primary_color,
    surface_color,
    text_color
):
    """
    Render one generated screen component.
    """

    component_type = component.get(
        "type",
        "text"
    )

    name = component.get(
        "name",
        "Component"
    )

    component_type = component_type.lower()

    # ---------------------------------------------
    # BUTTON
    # ---------------------------------------------

    if component_type == "button":

        render_button(
            name,
            primary_color
        )

    # ---------------------------------------------
    # INPUT
    # ---------------------------------------------

    elif component_type in [
        "input",
        "text_input",
        "search"
    ]:

        st.markdown(
            f"""
            <div style="
                background-color: {surface_color};
                border: 1px solid #D1D5DB;
                padding: 12px;
                border-radius: 8px;
                color: #6B7280;
                margin-bottom: 10px;
            ">
                🔍 {name}
            </div>
            """,
            unsafe_allow_html=True
        )

    # ---------------------------------------------
    # CARD
    # ---------------------------------------------

    elif component_type == "card":

        st.markdown(
            f"""
            <div style="
                background-color: {surface_color};
                padding: 18px;
                border-radius: 12px;
                border: 1px solid #E5E7EB;
                color: {text_color};
                margin-bottom: 12px;
            ">

                <strong>{name}</strong>

                <p style="
                    margin-top: 8px;
                    color: #6B7280;
                ">
                    Generated content preview
                </p>

            </div>
            """,
            unsafe_allow_html=True
        )

    # ---------------------------------------------
    # IMAGE
    # ---------------------------------------------

    elif component_type == "image":

        st.markdown(
            f"""
            <div style="
                background-color: #E5E7EB;
                height: 140px;
                border-radius: 10px;
                display: flex;
                align-items: center;
                justify-content: center;
                color: #6B7280;
                margin-bottom: 12px;
            ">
                🖼️ {name}
            </div>
            """,
            unsafe_allow_html=True
        )

    # ---------------------------------------------
    # NAVIGATION
    # ---------------------------------------------

    elif component_type in [
        "navigation",
        "navbar",
        "bottom_navigation"
    ]:

        st.markdown(
            f"""
            <div style="
                background-color: {surface_color};
                border-top: 1px solid #E5E7EB;
                padding: 15px;
                border-radius: 10px;
                text-align: center;
                color: {text_color};
            ">
                🏠 Home &nbsp;&nbsp;
                📱 Explore &nbsp;&nbsp;
                👤 Profile
            </div>
            """,
            unsafe_allow_html=True
        )

    # ---------------------------------------------
    # TEXT
    # ---------------------------------------------

    else:

        st.markdown(
            f"""
            <div style="
                color: {text_color};
                padding: 8px 0;
            ">
                {name}
            </div>
            """,
            unsafe_allow_html=True
        )


def render_screen(
    screen,
    design_system
):
    """
    Render one AI-generated screen.
    """

    # ---------------------------------------------
    # DESIGN SYSTEM COLORS
    # ---------------------------------------------

    primary_color = get_color(
        design_system,
        "primary",
        "#2563EB"
    )

    background_color = get_color(
        design_system,
        "background",
        "#F8FAFC"
    )

    surface_color = get_color(
        design_system,
        "surface",
        "#FFFFFF"
    )

    text_color = get_color(
        design_system,
        "text",
        "#111827"
    )

    # ---------------------------------------------
    # SCREEN INFORMATION
    # ---------------------------------------------

    screen_name = screen.get(
        "screen_name",
        "Generated Screen"
    )

    purpose = screen.get(
        "purpose",
        ""
    )

    components = screen.get(
        "components",
        []
    )

    # ---------------------------------------------
    # SCREEN HEADER
    # ---------------------------------------------

    st.markdown(
        f"""
        <div style="
            background-color: {surface_color};
            padding: 20px;
            border-radius: 12px 12px 0 0;
            border-bottom: 1px solid #E5E7EB;
        ">

            <div style="
                font-size: 22px;
                font-weight: 700;
                color: {text_color};
            ">
                {screen_name}
            </div>

            <div style="
                margin-top: 6px;
                color: #6B7280;
                font-size: 14px;
            ">
                {purpose}
            </div>

        </div>
        """,
        unsafe_allow_html=True
    )

    # ---------------------------------------------
    # SCREEN BODY
    # ---------------------------------------------

    st.markdown(
        f"""
        <div style="
            background-color: {background_color};
            padding: 20px;
            min-height: 400px;
            border-radius: 0 0 12px 12px;
        ">
        """,
        unsafe_allow_html=True
    )

    for component in components:

        render_component(
            component,
            primary_color,
            surface_color,
            text_color
        )

    st.markdown(
        "</div>",
        unsafe_allow_html=True
    )


def render_ui_preview(
    screens,
    design_system
):
    """
    Render all generated screens.
    """

    if not screens:

        st.info(
            "Generate screens first."
        )

        return

    if not design_system:

        st.info(
            "Generate the design system first."
        )

        return

    screen_list = screens.get(
        "screens",
        []
    )

    if not screen_list:

        st.warning(
            "No screens were generated."
        )

        return

    st.markdown(
        "### 🖼️ Generated UI Preview"
    )

    st.write(
        "This preview uses the AI-generated screens "
        "and design system."
    )

    # ---------------------------------------------
    # SCREEN SELECTOR
    # ---------------------------------------------

    screen_names = [
        screen.get(
            "screen_name",
            "Screen"
        )
        for screen in screen_list
    ]

    selected_name = st.selectbox(
        "Preview screen",
        screen_names
    )

    selected_screen = next(
        (
            screen
            for screen in screen_list
            if screen.get("screen_name")
            == selected_name
        ),
        None
    )

    if selected_screen:

        # Center the preview
        col1, col2, col3 = st.columns(
            [1, 2, 1]
        )

        with col2:

            render_screen(
                selected_screen,
                design_system
            )