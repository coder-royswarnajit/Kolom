import streamlit as st
import pytesseract
from PIL import Image, ImageDraw, ImageFont
import textwrap
import io



pytesseract.pytesseract.tesseract_cmd = r"C:/Program Files/Tesseract-OCR/tesseract.exe"

st.set_page_config(page_title="Kolom", layout="wide")
st.title("Create Handwriting")
st.markdown("Convert images containing text or write directly into beautiful handwritten versions!")


st.sidebar.header("Settings")
font_size = st.sidebar.slider("Font Size", 20, 60, 42)
line_spacing = st.sidebar.slider("Line Spacing", 40, 80, 60)
text_width = st.sidebar.slider("Text Width (characters per line)", 20, 60, 40)

def generate_handwritten_image(text, font_size, line_spacing, text_width):
    """Generate handwritten image from text"""
    page = Image.new("RGB", (1240, 1754), "white")
    draw = ImageDraw.Draw(page)

    try:
        font = ImageFont.truetype("Roy_Handwriting.ttf", font_size)
    except:
        st.error("Custom Font file not found in the same directory.")
        return None

    margin = 100
    offset = 100
    for line in textwrap.wrap(text, width=text_width):
        draw.text((margin, offset), line, font=font, fill=(0, 0, 200))
        offset += line_spacing

    return page

def process_text_to_handwriting(text, display_column, download_key):
    """Process text to handwriting: generate image, display, and provide download"""
    with st.spinner("Generating handwritten version..."):
        page = generate_handwritten_image(text, font_size, line_spacing, text_width)

        if page:
            with display_column:
                st.subheader("Handwritten Version")
                st.image(page, use_column_width=True)

            # Download button
            buf = io.BytesIO()
            page.save(buf, format='PNG')
            buf.seek(0)

            st.download_button(
                label="Download Handwritten Image",
                data=buf,
                file_name="handwritten_output.png",
                mime="image/png",
                key=download_key
            )
            return True
    return False




# Create tabs
tab1, tab2 = st.tabs(["Upload Image", " Write Text"])

# Tab 1: Upload Image
with tab1:
    st.header("Upload an Image")
    st.markdown("Upload an image containing text to convert it to handwriting.")

    
    uploaded_file = st.file_uploader("Choose an image file", type=['png', 'jpg', 'jpeg', 'bmp', 'tiff'])

    if uploaded_file is not None:
    
        col1, col2 = st.columns(2)

        with col1:
            st.subheader("Original Image")
            image = Image.open(uploaded_file)
            st.image(image, use_column_width=True)

        with st.spinner("Extracting text from image..."):
            text = pytesseract.image_to_string(image)

        st.subheader("Extracted Text")
        st.text_area("Text content:", text, height=150, key="extracted_text")

        if text.strip():
            col1, col2 = st.columns(2)
            process_text_to_handwriting(text, col2, "download_image")
        else:
            st.warning("No text was extracted from the image. Please try a different image with clearer text.")

    else:
        st.info("Please upload an image file to get started!")





# Tab 2: Write Text
with tab2:
    st.header("Write Your Text")
    st.markdown("Type or paste your text directly to convert it to handwriting.")

    
    user_text = st.text_area(
        "Enter your text:",
        height=200,
        placeholder="Type your text here...",
        help="Enter the text you want to convert to handwriting."
    )

    if user_text.strip():
        col1, col2 = st.columns(2)

        with col1:
            st.subheader("Your Text")
            st.text_area("Text content:", user_text, height=200, disabled=True, key="user_text_display")

        process_text_to_handwriting(user_text, col2, "download_text")
    else:
        st.info("Please enter some text to get started!")
