# Importing required libraries
import streamlit as st
import streamlit.components.v1 as components
from streamlit_option_menu import option_menu
import os
import io
import base64

from homepage import homepage_v3
from dashboard import demo_dashboard
from auth.login_ui import create_login_panel
from utils.load import custom_footer
from utils.load import apply_custom_style

if "lang" not in st.session_state:
    st.session_state.lang = "en"

# TRANSLATE
# =============================================================================================================
import gettext

_gettext = gettext.gettext

try:
    localizator = gettext.translation(
        "base", localedir="locales", languages=[st.session_state.lang]
    )
    localizator.install()
    _gettext = localizator.gettext
except Exception as e:
    print("inside exception")
    print(e)
# =============================================================================================================

def session_state_lang_change_callback():
    st.session_state['past'] = []
    st.session_state['generated'] = []
    st.session_state.text_value = ''

st.set_page_config(
    page_title=_gettext("Emotion Detection Using Voice & Speech"), layout="wide", page_icon="ui_assets/images/algo-logo.png")

apply_custom_style()
# Display Header


def navbar():
    with open("ui_assets/images/algo-logo.png", "rb") as img_file:
        brand_image = base64.b64encode(img_file.read()).decode()

    app_name1 = _gettext("Applications Powered By Large Language Models")
    navbar1, navbar_lang = st.columns([0.92, 0.08])
    with navbar1:
        navbar_style = """
        <style>
        .navbar { display: flex; flex-direction: column; justify-content: space-between; align-items: center; padding: 1rem 2rem; background-color: #E1EDFA; border-radius: 5px;}
        @media (min-width: 768px) { .navbar { flex-direction: row; } }
        .navbar-item { display: flex; align-items: center; }
        .navbar-links-buttons { display: flex; gap: 1rem; align-items: center; }
        .navbar-links-buttons a { color: #263557; text-decoration: none; }
        .navbar-buttons a { text-decoration: none; color:white; }
        .navbar-title-logo { display: flex; align-items: center; }   
        .app-name { font-size: 1.5rem; font-weight: bold; margin-left: 1rem; padding: 0.5rem 0; }
        .navbar-tabs { display: flex; gap: 1rem; }
        .tab-item { font-size: 1rem; font-weight: bold; color: #263557; text-decoration: none; }
        .navbar-buttons { display: flex; gap: 1rem; }
        .button { color: white; background-color: #799BE6; border: none; border-radius: 4px; padding: 5px 10px; text-align: center; text-decoration: none; display: inline-block; font-size: 16px; margin: 4px 2px; cursor: pointer; }
        .lang-selector { padding: 5px; font-size: 1rem; }
        </style>
        """

        llm_dashboard_text = "LLM Dashboard" if st.session_state.lang == "en" else "LLMダッシュボード"
        
        navbar_html = f"""
        <div class="navbar">
                <div class="navbar-title-logo">
                    <img src="data:image/png;base64,{brand_image}" width="70">
                    <h3 class="app-name">{app_name1}</h3>
                </div>
                <div class="navbar-links-buttons">
                    <div class = "navbar-buttons">
                        <button class="button">
                            <a href="https://apps.onestop.ai/llm-dashboard/" target="_blank">{llm_dashboard_text}</a>
                        </button>
                    </div>
                </div>
        </div>
        """
        st.markdown(navbar_html + navbar_style, unsafe_allow_html=True)

    with navbar_lang:
        option = st.selectbox(
            label="Language Selector",
            options=("en", "ja"),
            label_visibility="collapsed",
            key="lang",
            on_change=session_state_lang_change_callback
        )

    navbarJs = """
        <script>
        var navbar = window.parent.document.querySelector('div[data-testid="stHorizontalBlock"]');
        navbar.style.backgroundColor = '#E1EDFA';
        navbar.style.gap = 0;
        var selectbox = navbar.children[1]
        selectbox.style.padding = '1.5rem 0.5rem';
        </script>
        """
    components.html(navbarJs, height=0, width=0)

# Call navbar function
navbar()

h1_text = "Emotion Detection Using Voice & Speech"
h2_text = "Detecting emotions through intelligent analysis of voice and speech"

st.markdown(f"""
<div style="text-align: center;">
    <h1 style="font-weight: 600; color: #0a4e8d; text-shadow: 0px 2px 4px rgba(0,0,0,0.2);">{h1_text}</h1>
    <h2 style="font-weight: 300; color: #555;">{h2_text}</h2>
</div>
""", unsafe_allow_html=True)

def FAQSection(_gettext):
    faq_list = [
        {"question": _gettext("What is Emotion Detection Using Voice & Speech?"),
         "answer": _gettext("Emotion detection is the process of analyzing voice signals to identify human emotions like happiness, sadness, anger, fear, or neutrality using AI and machine learning techniques.")},
        {"question": _gettext("How accurate is the system?"),
         "answer": _gettext("Accuracy depends on training data and audio quality. With deep learning and noise filtering, it can achieve 80–95% accuracy in controlled environments.")},
        {"question": _gettext("Can it work in real-time?"),
         "answer": _gettext("Yes, real-time emotion detection is possible, making it suitable for call centers, virtual assistants, and live monitoring applications.")},
        {"question": _gettext("Does background noise affect results?"),
         "answer": _gettext("Excessive noise can impact accuracy, but advanced preprocessing and noise reduction algorithms minimize this effect.")},
        {"question": _gettext("Where can emotion detection be applied?"),
         "answer": _gettext("It is widely used in customer support, mental health monitoring, e-learning platforms, security, and entertainment industries.")},
        {"question": _gettext("Is it language-dependent?"),
         "answer": _gettext("The system can be trained on multiple languages. However, emotion is more related to tone and pitch than words, so it works across languages with minimal adaptation.")},
    ]

    faq_styles = """
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=DM+Sans:ital,opsz,wght@0,9..40,100..1000;1,9..40,100..1000&display=swap" rel="stylesheet">
    <style>
    .faq-section { padding: 1rem 5vw; }
    .faq-section-title-div { display: flex; justify-content: center; align-items: center; }
    .faq-section-title { padding: 0.5rem 1rem; border-radius: 0.5rem; text-align: center; font-family: 'Poppins', sans-serif; font-size: 1.5rem; font-weight: 400; background-color: #799BE6; color: white; }
    .faq-section-questions-list { width: 75%; padding: 1rem 0; margin: 0 auto; }
    .faq-section-question-split { display: flex; align-items: start; padding: 1rem 0; border-bottom: 1px solid #789BE6; }
    .faq-section-question-answer { font-family: 'DM Sans', 'Poppins', sans-serif; flex-grow: 1; }
    .faq-section-question { margin: 0.5rem 0; font-size: 1.5rem; font-weight: 500; color: #789BE6; }
    .faq-section-answer { margin: 0.5rem 0; font-size: 1.25rem; color: #6F6C90; overflow: hidden; overflow-y: scroll; }
    .faq-section-question-dropdown { background-color: transparent; border: none; outline: none; cursor: pointer; padding: 0.5rem; }
    .faq-section-question-dropdown:hover { border: none; outline: none; }
    .faq-section-question-dropdown-img { width: 2rem; }
    </style>
    """

    faq_questions_html = ""
    for i in range(len(faq_list)):
        faq = faq_list[i]
        faq_questions_html += f"""<div class="faq-section-question-split">
            <div class="faq-section-question-answer">
                <div class="faq-section-question">{faq['question']}</div>
                <div id="faq-section-answer-{i}" class="faq-section-answer" style="max-height:0px;">{faq['answer']}</div>
            </div>
            <button id="faq-section-question-dropdown-{i}" class="faq-section-question-dropdown">
                <img class="faq-section-question-dropdown-img" alt="close" src="data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIxZW0iIGhlaWdodD0iMWVtIiB2aWV3Qm94PSIwIDAgMjQgMjQiPjxwYXRoIGZpbGw9ImN1cnJlbnRDb2xvciIgZD0iTTE4IDEyLjk5OGgtNXY1YTEgMSAwIDAgMS0yIDB2LTVINmExIDEgMCAwIDEgMC0yaDV2LTVhMSAxIDAgMCAxIDIgMHY1aDVhMSAxIDAgMCAxIDAgMiIvPjwvc3ZnPg=="/>
            </button>
        </div>"""

    faq_section_title = _gettext("Frequently Asked Questions")

    faq_html = f"""
    <div class="faq-section">
        <div class="faq-section-title-div">
            <div class="faq-section-title">{faq_section_title}</div>
        </div>
        <div class="faq-section-questions-list">{faq_questions_html}</div>
    </div>
    """

    faq_js = """
    <script>
    const faqDropdownButtons = window.parent.document.querySelectorAll('.faq-section-question-dropdown');
    const faqAnswers = window.parent.document.querySelectorAll('.faq-section-answer');
    faqDropdownButtons.forEach((button, index) => {
        button.addEventListener('click', () => {
            const answer = faqAnswers[index];
            if (answer.style.maxHeight === '0px') {
                answer.style.maxHeight = 'fit-content';
                button.children[0].src = 'data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIxZW0iIGhlaWdodD0iMWVtIiB2aWV3Qm94PSIwIDAgMjQgMjQiPjxwYXRoIGZpbGw9ImN1cnJlbnRDb2xvciIgZD0iTTE4IDEyLjk5OEg2YTEgMSAwIDAgMSAwLTJoMTJhMSAxIDAgMCAxIDAgMiIvPjwvc3ZnPg==';
            } else {
                answer.style.maxHeight = '0px';
                button.children[0].src = 'data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIxZW0iIGhlaWdodD0iMWVtIiB2aWV3Qm94PSIwIDAgMjQgMjQiPjxwYXRoIGZpbGw9ImN1cnJlbnRDb2xvciIgZD0iTTE4IDEyLjk5OGgtNXY1YTEgMSAwIDAgMS0yIDB2LTVINmExIDEgMCAwIDEgMC0yaDV2LTVhMSAxIDAgMCAxIDIgMHY1aDVhMSAxIDAgMCAxIDAgMiIvPjwvc3ZnPg==';
            }
        });
    });
    </script>
    """

    st.markdown(faq_styles + faq_html, unsafe_allow_html=True)
    components.html(faq_js, height=0, width=0)

if "option_menu" not in st.session_state:
    st.session_state.option_menu = "Overview"

if st.session_state.get("demo_button", False):
    st.session_state["manual_select"] = 1
    manual_select = st.session_state["manual_select"]
else:
    manual_select = None

selected_tab = option_menu(
    None,
    [_gettext("Overview"), _gettext("Demo")],
    icons=["house-fill", "arrow-up-circle-fill"],
    key="option_menu",
    menu_icon="cast",
    default_index=0,
    orientation="horizontal",
    manual_select=manual_select,
    styles={
        "container": {"padding": "0.01", "background-color": "#E1EDFA00"},
        "nav-link": {"font-size": "15px", "color": "grey", "text-align": "center", "margin": "0px",
                     "--hover-color": "#E1EDFA", "--background-color": "grey", "background-color": "rgb(33 61 120 / 21%)"},
        "nav-link-selected": {"background-color": "#789BE600", "color": "#789BE6"},
    },
)


with st.container():
    st.markdown(
        """
        <div style="
            background-color: #0a4e8d;  /* Blue background */
            color: white;                /* White text */
            text-align: center;          /* Centered text */
            padding: 2rem;               /* Some padding */
            border-radius: 10px;         /* Rounded corners */
            font-size: 1.5rem;           /* Larger text */
            width: 70%;                /* Full width */
            align-items: center;
            margin: 0 auto;              /* Center the container */
        ">
            This is a demo version of the application. 
            For full features, please contact us . 
           
        </div>
        """,
        unsafe_allow_html=True
    )


if st.session_state.option_menu in ["Overview", "概要"]:
    homepage_v3(_gettext)
    custom_footer(_gettext)

elif st.session_state.option_menu in ["Demo", "デモ"]:
    # Readjusting the styling for demo dashboard containers
    st.markdown("""
    <style>
        div[data-testid="column"]:nth-of-type(1) { align-items: center } 
        div[data-testid="column"]:nth-of-type(2) { text-align: start; } 
        div[data-testid="column"]:nth-of-type(3) { text-align: center; } 
    </style>""", unsafe_allow_html=True)
    
    tab1, login_tab = st.tabs([_gettext("Demo Dashboard"), _gettext("Login")])

    with login_tab:
        col1, login_column, col3 = st.columns((1, 1, 1))
        with login_column:
            create_login_panel(_gettext)
        custom_footer(_gettext)

    with tab1:
        demo_dashboard(_gettext)
        st.markdown("<br><br><br>", unsafe_allow_html=True)
        FAQSection(_gettext)
        custom_footer(_gettext)

elif st.session_state.option_menu in ["Login", "ログイン"]:
    col1, login_column, col3 = st.columns((1, 1, 1))
    with login_column:
        create_login_panel(_gettext)
    custom_footer(_gettext)

elif st.session_state.option_menu in ["Contact us", "お問い合わせ"]:
    st.markdown("<br><br><br><br><br><br><br><br><br>", unsafe_allow_html=True)
    custom_footer(_gettext)
