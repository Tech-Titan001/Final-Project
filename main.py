# #pip install streamlit
#
#
#
# import streamlit as st
#
# st.title("My First Streamlit App")
#
# st.write("Hello World!")
#
#
# """import streamlit as st
#
# st.title("Main Title")
#
# st.header("Header")
#
# st.subheader("Sub Header")
#
# st.text("Simple text")
#
# st.markdown("**Bold Text**")""
#
#
#
# """import streamlit as st
#
# name = st.text_input("Enter your name")
#
# if name:
#     st.write("Hello", name)"""
#
#
#
#
#
# """import streamlit as st
# age = st.number_input(
#     "Enter Age",
#     min_value=1,
#     max_value=100
# )
#
# st.write("Age:", age)"""
#
#
# """value = st.slider(
#     "Select Value",
#     0,
#     100,
#     50
# )
#
# st.write(value)"""
#
#
# """import streamlit as st
# if st.button("Click Me"):
#     st.success("Button Pressed!")"""
#
# """
#
#
#
#
#
#
# language = st.selectbox(
#     "Choose Language",
#     ["Python", "C++", "Java"]
# )
#
# st.write(language)
# """

import streamlit as st
from PIL import Image

# st.set_page_config(
#     page_title="Image Uploader",
#     page_icon="🎥"
# )
#
# st.title("Image Uploader")
# st.write("Upload your image")
#
# uploaded_files = st.file_uploader(
#     "Choose Images",
#     type=["png", "jpg", "jpeg"],
#     accept_multiple_files=True
# )
#
# if uploaded_files:
#     st.success(
#         f"{len(uploaded_files)} image(s) uploaded successfully"
#     )
#
#     for file in uploaded_files:
#         image = Image.open(file)
#
#         st.image(
#             image,
#             caption=file.name,
#             use_container_width=True
#         )
#
#         st.write("Filename:", file.name)
#         st.write("Format:", image.format)
#         st.write("Size:", image.size)
# st.write("---")
#
#
#
#
# import streamlit as st
# from PIL import Image
# st.set_page_config(
#     page_title="Aaryan's portfolio",
#     layout="wide"
# )
# # sidebar
# page = st.sidebar.radio(
#     "Navigation",
#     ["Home","About me","Projects","Skills","Contact"]
# )
# # Home Page
# if page == "Home":
#     st.title("WELCOME TO AARYAN'S PORTFOLIO")
#
#     col1, col2 = st.columns([1, 2])
#     image = Image.open("C:/Users/Gaming PC 1/Downloads/doom.jpg")
#
#     with col1:
#         st.image(
#             image,
#             caption="Picture"
#
#         )
#     with col2:
#         st.header("Aaryan")
#         st.subheader("Gaming|Robotics")
#         st.write("My projects reflect my passion for robotics, coding, and technology. I have worked on a variety of innovative projects involving Arduino, ESP32, sensors, motor drivers, and automation systems, combining hardware and software to solve real-world challenges. From building and programming competition robots to developing smart systems and experimenting with IoT technologies, each project has strengthened my problem-solving, teamwork, and programming skills. Through these hands-on experiences, I continue to explore new technologies, improve my technical expertise, and transform creative ideas into practical and impactful solutions.")
# elif page == "About me":
#     st.title("About me")
#     st.write(
#         "I am Aaryan, The Tech Titan, a passionate technology enthusiast with a strong interest in Minecraft, robotics, coding, and emerging technologies. I enjoy spending my time creating innovative projects, programming robots, and exploring the world of technology. Minecraft has helped me develop creativity, problem-solving skills, and engineering thinking through building complex structures and redstone systems. Alongside gaming, I actively participate in robotics competitions, where I design, build, and program robots using platforms such as Arduino and ESP32. I also enjoy coding in Python and continuously learning about electronics, automation, artificial intelligence, and cybersecurity. My curiosity and dedication motivate me to keep improving my technical skills and turn creative ideas into real-world solutions."
#         )


import streamlit as st
from PIL import Image
import google.generativeai as genai

# Gemini API Key
GEMINI_API_KEY = st.secrets["GEMINI_API_KEY"]

genai.configure(api_key=GEMINI_API_KEY)

model = genai.GenerativeModel("gemini-2.5-flash")

# Streamlit UI
st.set_page_config(
    page_title="Generative AI",
    layout="centered"
)

st.title("An Item Price Estimator")

st.write(
    "Upload an image and provide a description. "
    "Gemini will analyze the item and estimate its market value."
)

uploaded_file = st.file_uploader(
    "Upload an image",
    type=["png", "jpg", "jpeg", "webp"]
)

description = st.text_area(
    "Item Description",
    placeholder="Example: Used iPhone 14 Pro 256 GB, excellent condition, purchased in 2023..."
)

# Price Estimation
if st.button("Estimate Price"):

    if uploaded_file is None:
        st.warning("Please upload an image.")
        st.stop()

    image = Image.open(uploaded_file)

    st.image(
        image,
        caption="Uploaded Item",
        use_container_width=True
    )

    prompt = f"""
You are an expert product valuation specialist.

Analyze the uploaded image and the user's description.

User Description:
{description}

Determine:
1. What the item appears to be.
2. Its likely condition.
3. Estimated price range in USD.
4. Estimated price range in INR.
5. Confidence score (0–100%).
6. Key factors affecting the valuation.
7. A short summary.

Return the answer in clean Markdown format.
"""

    try:
        with st.spinner("Analyzing item and estimating its value..."):

            response = model.generate_content(
                [prompt, image]
            )

        st.subheader("Estimated Value")
        st.markdown(response.text)

    except Exception as e:
        st.error(f"Error: {e}")