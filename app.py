import streamlit as st

st.set_page_config(
    page_title="Greeting App",
    page_icon="👋",
    layout="centered",
)

# Theme persistence via query params (Streamlit workaround for localStorage)
# We use session_state to track theme
if "theme" not in st.session_state:
    st.session_state.theme = "dark"

# Theme toggle in header area
col1, col2 = st.columns([8, 1])
with col2:
    if st.session_state.theme == "dark":
        if st.button("☀️", help="Switch to Light Mode"):
            st.session_state.theme = "light"
            st.rerun()
    else:
        if st.button("🌙", help="Switch to Dark Mode"):
            st.session_state.theme = "dark"
            st.rerun()

# Apply theme via CSS injection
if st.session_state.theme == "dark":
    bg_color = "#0e1117"
    card_bg = "#1e2130"
    text_color = "#f0f2f6"
    subtext_color = "#a0a8b8"
    input_bg = "#262d3d"
    input_border = "#3d4a6b"
    input_text = "#f0f2f6"
    button_bg = "#4f8ef7"
    button_hover = "#3a6fd8"
    button_text = "#ffffff"
    greeting_bg = "#1a2545"
    greeting_border = "#4f8ef7"
    greeting_text = "#7eb3ff"
    placeholder_color = "#6b7a99"
    toggle_bg = "#1e2130"
    toggle_border = "#3d4a6b"
else:
    bg_color = "#f5f7fa"
    card_bg = "#ffffff"
    text_color = "#1a1f2e"
    subtext_color = "#5a6380"
    input_bg = "#f0f4ff"
    input_border = "#c0ccee"
    input_text = "#1a1f2e"
    button_bg = "#3a6fd8"
    button_hover = "#2a5bc4"
    button_text = "#ffffff"
    greeting_bg = "#eef4ff"
    greeting_border = "#3a6fd8"
    greeting_text = "#1a4a9e"
    placeholder_color = "#9aa3be"
    toggle_bg = "#ffffff"
    toggle_border = "#c0ccee"

css = f"""
<style>
    /* Global background and text */
    .stApp {{
        background-color: {bg_color} !important;
        color: {text_color} !important;
    }}

    /* Main content area */
    .main .block-container {{
        background-color: {bg_color} !important;
        padding-top: 2rem;
    }}

    /* Card container */
    .greeting-card {{
        background-color: {card_bg};
        border-radius: 16px;
        padding: 2.5rem 2rem;
        box-shadow: 0 4px 24px rgba(0,0,0,0.15);
        margin: 1rem auto;
    }}

    /* All text elements */
    h1, h2, h3, h4, h5, h6, p, label, .stMarkdown p {{
        color: {text_color} !important;
    }}

    /* Subheader / subtitle text */
    .subtitle {{
        color: {subtext_color} !important;
        font-size: 1.05rem;
    }}

    /* Input fields */
    .stTextInput > div > div > input {{
        background-color: {input_bg} !important;
        color: {input_text} !important;
        border: 1.5px solid {input_border} !important;
        border-radius: 10px !important;
        font-size: 1rem !important;
        padding: 0.6rem 1rem !important;
    }}

    .stTextInput > div > div > input::placeholder {{
        color: {placeholder_color} !important;
    }}

    .stTextInput > div > div > input:focus {{
        border-color: {button_bg} !important;
        box-shadow: 0 0 0 2px {button_bg}33 !important;
    }}

    /* Text area */
    .stTextArea > div > div > textarea {{
        background-color: {input_bg} !important;
        color: {input_text} !important;
        border: 1.5px solid {input_border} !important;
        border-radius: 10px !important;
    }}

    /* Labels */
    .stTextInput label, .stTextArea label, .stSelectbox label {{
        color: {text_color} !important;
        font-weight: 600 !important;
    }}

    /* Buttons */
    .stButton > button {{
        background-color: {button_bg} !important;
        color: {button_text} !important;
        border: none !important;
        border-radius: 10px !important;
        font-size: 1rem !important;
        font-weight: 600 !important;
        padding: 0.5rem 1.5rem !important;
        cursor: pointer !important;
        transition: background-color 0.2s !important;
    }}

    .stButton > button:hover {{
        background-color: {button_hover} !important;
    }}

    /* Toggle button (top-right) */
    [data-testid="column"]:last-child .stButton > button {{
        background-color: {toggle_bg} !important;
        color: {text_color} !important;
        border: 1.5px solid {toggle_border} !important;
        border-radius: 50% !important;
        width: 42px !important;
        height: 42px !important;
        padding: 0 !important;
        font-size: 1.1rem !important;
    }}

    /* Greeting result box */
    .greeting-result {{
        background-color: {greeting_bg};
        border: 2px solid {greeting_border};
        border-radius: 12px;
        padding: 1.2rem 1.5rem;
        margin-top: 1.5rem;
        color: {greeting_text} !important;
        font-size: 1.2rem;
        font-weight: 600;
        text-align: center;
    }}

    /* Selectbox */
    .stSelectbox > div > div {{
        background-color: {input_bg} !important;
        color: {input_text} !important;
        border: 1.5px solid {input_border} !important;
        border-radius: 10px !important;
    }}

    /* Selectbox dropdown */
    .stSelectbox [data-baseweb="select"] > div {{
        background-color: {input_bg} !important;
        color: {input_text} !important;
    }}

    /* Divider */
    hr {{
        border-color: {input_border} !important;
        margin: 1.5rem 0 !important;
    }}

    /* Sidebar (if any) */
    [data-testid="stSidebar"] {{
        background-color: {card_bg} !important;
    }}

    /* Remove Streamlit branding */
    #MainMenu, footer, header {{visibility: hidden;}}

    /* Column alignment */
    [data-testid="column"] {{
        align-items: center;
    }}
</style>
"""

st.markdown(css, unsafe_allow_html=True)

with col1:
    st.markdown(f"<h1 style='margin:0; color:{text_color};'>👋 Greeting App</h1>", unsafe_allow_html=True)

st.markdown(f"<p class='subtitle' style='color:{subtext_color}; margin-bottom:1.5rem;'>Generate a personalized greeting for anyone!</p>", unsafe_allow_html=True)

st.markdown("---")

# Greeting type options
greeting_types = {
    "Hello": "Hello",
    "Good Morning": "Good morning",
    "Good Afternoon": "Good afternoon",
    "Good Evening": "Good evening",
    "Welcome": "Welcome",
    "Hey": "Hey",
    "Greetings": "Greetings",
    "Howdy": "Howdy",
}

col_name, col_type = st.columns([3, 2])

with col_name:
    name = st.text_input("Your Name", placeholder="Enter a name...", max_chars=50)

with col_type:
    greeting_choice = st.selectbox("Greeting Style", list(greeting_types.keys()))

message = st.text_input(
    "Custom Message (optional)",
    placeholder="Add a personal touch...",
    max_chars=200,
)

col_btn, _ = st.columns([2, 5])
with col_btn:
    greet_clicked = st.button("Generate Greeting", use_container_width=True)

if greet_clicked:
    if not name.strip():
        st.warning("Please enter a name to greet!")
    else:
        greeting_prefix = greeting_types[greeting_choice]
        clean_name = name.strip().title()
        if message.strip():
            greeting_text = f"{greeting_prefix}, {clean_name}! {message.strip()}"
        else:
            greeting_text = f"{greeting_prefix}, {clean_name}! Hope you have a wonderful day!"

        st.markdown(
            f'<div class="greeting-result">🎉 {greeting_text}</div>',
            unsafe_allow_html=True,
        )
