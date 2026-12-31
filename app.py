from pathlib import Path

import streamlit as st

st.set_page_config(
    page_title="For Cinnamon Roll | 2027",
    page_icon="💌",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
    <style>
    #MainMenu, footer, header { visibility: hidden; }
    .block-container { max-width: 100%; padding: 0; }
    </style>
    """,
    unsafe_allow_html=True,
)

card_path = Path(__file__).with_name("new-year-2027.html")
st.components.v1.html(
    card_path.read_text(encoding="utf-8"),
    height=920,
    scrolling=False,
)