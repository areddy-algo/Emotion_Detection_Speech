import base64
import streamlit as st
from utils.load import custom_footer
from utils.load import apply_custom_style



# Function to convert image to base64
def image_to_base64(image_path):
    with open(image_path, "rb") as img_file:
        return base64.b64encode(img_file.read()).decode()

def homepage_v3(_gettext):
    
    apply_custom_style()
    # Styling for the 'Try Demo' button
    button_style = """
    <style>
    div.stButton > button:first-child {
        display: inline-block;
        padding: 10px 20px;
        margin: 10px 0;
        border-radius: 25px;
        background-color: #0a4e8d;
        color: white;
        border: none;
        cursor: pointer;
        font-size: 18px;
        transition: background-color 0.3s, box-shadow 0.3s;
    }
    div.stButton > button:first-child:hover {
        background-color: #00008b;
        box-shadow: 0 4px 8px 0 rgba(0,0,0,0.2);
    }
    @media (max-width: 768px) {
        div.stButton > button:first-child {
            padding: 8px 15px;
            font-size: 16px;
        }
    }
    @media (max-width: 480px) {
        div.stButton > button:first-child {
            padding: 6px 12px;
            font-size: 14px;
            width: 80%;
            margin: 10px auto;
            display: block;
        }
    }
    </style>
    """
    
    st.markdown(button_style, unsafe_allow_html=True)

    

    

     # --- Flowchart Section ---
    icon_paths = [
        "ui_assets/images/icon1.png",
        "ui_assets/images/icon2.png",
        "ui_assets/images/icon3.png",
    ]
    
    icon_base64 = [image_to_base64(path) for path in icon_paths]

    # Text for each flow chart container 
    steps = [
        {
            "icon": icon_base64[0],
            "text": "Choose the audio file  ."
        },
        {
            "icon": icon_base64[1],
            "text": "Analyse the audio file using AI power."
        },
        {
            "icon": icon_base64[2],
            "text": "Find Out the emotion in the audio fie."
        },
    ]

    st.markdown("""
    <style>
    .flowchart-container {
        display: flex;
        flex-wrap: wrap;
        justify-content: center;
        align-items: center;
        gap: 0px;
        margin-bottom: 40px;
        margin-top: 10px;
    }
    .flow-step {
        background: linear-gradient(135deg, #e3f0ff 60%, #f4f8ff 100%);
        border-radius: 18px;
        box-shadow: 0 4px 16px rgba(100,149,237,0.10);
        padding: 22px 18px 22px 18px;
        width: 260px;
        height: 280px;
        font-size: 17px;
        color: #222;
        font-family: 'Poppins', sans-serif;
        border-left: 7px solid #4169E1;
        display: flex;
        flex-direction: column;
        align-items: center;
        margin-bottom: 0px;
        position: relative;
        transition: box-shadow 0.2s;
        margin-right: 0px;
    }
    .flow-step img {
        width: 100px;
        height: 100px;
        margin-bottom: 10px;
    }
    .flow-arrow {
        font-size: 40px;
        color: #4169E1;
        margin: 0 10px;
        vertical-align: middle;
        margin-bottom: 30px;
    }
    .highlight {
        background: #ffe066;
        color: #222;
        font-weight: bold;
        padding: 2px 6px;
        border-radius: 6px;
        box-shadow: 0 2px 8px #ffe06655;
    }
    @media (max-width: 900px) {
        .flowchart-container {
            flex-direction: column;
            gap: 0px;
        }
        .flow-arrow {
            transform: rotate(90deg);
            margin: 10px 0;
        }
    }
    </style>
    """, unsafe_allow_html=True)

    flow_html = '<div class="flowchart-container">'
    for i, step in enumerate(steps):
        flow_html += f"""
        <div class="flow-step">
            <img src="data:image/png;base64,{step['icon']}" alt="icon"/>
            <div>{step['text']}</div>
        </div>
        """
        if i < len(steps) - 1:
            flow_html += '<span class="flow-arrow">&#8594;</span>'  # Unicode right arrow
    flow_html += '</div>'

    st.markdown(flow_html, unsafe_allow_html=True)

    # # Columns for Try Demo button
    # left_col, button_col, right_col = st.columns([4, 1, 4])
    # with button_col:
    #     st.button("Try Demo", key='demo_button')
    