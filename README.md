# ✍️ Kolom - Create Handwriting

A modern Streamlit web application that transforms digital text into beautiful handwritten-style documents. Convert images containing text via OCR or type directly to create personalized handwritten notes, letters, and documents.

![Handwriting Converter](https://img.shields.io/badge/Streamlit-Web%20App-blue) ![Python](https://img.shields.io/badge/Python-3.7+-green) ![OCR](https://img.shields.io/badge/OCR-Tesseract-orange)

## ✨ Features

### 📤 Image to Handwriting
- **OCR Technology**: Extract text from images using Tesseract OCR
- **Multiple Formats**: Support for PNG, JPG, JPEG, BMP, TIFF files
- **Smart Extraction**: Automatic text recognition with preview

### ✍️ Direct Text Input
- **Type & Convert**: Write or paste text directly
- **No OCR Required**: Works without Tesseract installation
- **Instant Preview**: Real-time text conversion

### 🎨 Customization Options
- **Font Size Control**: Adjust text size (20-60px)
- **Line Spacing**: Customize spacing between lines (40-80px)
- **Text Width**: Control characters per line (20-60)
- **Custom Font**: Uses personalized handwriting font

### 💾 Export & Download
- **High-Quality PNG**: Download handwritten images
- **One-Click Export**: Instant download functionality
- **Standard Format**: Compatible with all image viewers

## 🚀 Quick Start

### Prerequisites
- **Python 3.7+**
- **Tesseract OCR** (optional, only for image upload)
- **Custom Font File** (`Roy_Handwriting.ttf`)

### Installation

1. **Clone the Repository**
   ```bash
   git clone <repository-url>
   cd handwriting-converter
   ```

2. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Install Tesseract OCR** (for image upload feature)
   - Download from: [Tesseract OCR](https://github.com/UB-Mannheim/tesseract/wiki)
   - Update path in `app.py` if needed:
   ```python
   pytesseract.pytesseract.tesseract_cmd = r"C:/Program Files/Tesseract-OCR/tesseract.exe"
   ```

4. **Add Font File**
   - Place `Roy_Handwriting.ttf` in the same directory as `app.py`

### Running the Application

```bash
streamlit run app.py
```

Open your browser and navigate to: `http://localhost:8501`

## 📖 Usage Guide

### Method 1: Upload Image
1. Click the **"📤 Upload Image"** tab
2. Upload an image containing text
3. Wait for OCR text extraction
4. Review extracted text in the preview
5. Adjust settings in the sidebar if needed
6. Download your handwritten version

### Method 2: Write Text
1. Click the **"✍️ Write Text"** tab
2. Type or paste your text in the input area
3. See instant preview of your handwritten text
4. Customize appearance using sidebar controls
5. Download the final result

### Customization Settings

| Setting | Range | Description |
|---------|-------|-------------|
| **Font Size** | 20-60 | Controls text size |
| **Line Spacing** | 40-80 | Space between lines |
| **Text Width** | 20-60 | Characters per line |

## 🛠️ Technical Details

### Dependencies
```
streamlit>=1.28.0
pytesseract>=0.3.10
Pillow>=10.0.0
```

### Architecture
- **Frontend**: Streamlit web interface
- **OCR Engine**: Tesseract OCR for text extraction
- **Image Processing**: PIL/Pillow for image manipulation
- **Font Rendering**: Custom TTF font for handwriting style

### File Structure
```
handwriting-converter/
├── app.py                 # Main Streamlit application
├── requirements.txt       # Python dependencies
├── README.md             # This file
├── Roy_Handwriting.ttf   # Custom handwriting font
└── image.jpg            # Sample image (optional)
```

## 🔧 Configuration

### Font Path
Update the font path in `app.py` if your font file is located elsewhere:
```python
font = ImageFont.truetype("path/to/Roy_Handwriting.ttf", font_size)
```

### Tesseract Path
Modify the Tesseract executable path for your system:
```python
pytesseract.pytesseract.tesseract_cmd = r"/path/to/tesseract"
```

## 📝 API Reference

### Core Functions

#### `generate_handwritten_image(text, font_size, line_spacing, text_width)`
Creates a handwritten image from input text.

**Parameters:**
- `text` (str): Text to convert
- `font_size` (int): Font size in pixels
- `line_spacing` (int): Space between lines
- `text_width` (int): Characters per line

**Returns:** PIL Image object

#### `process_text_to_handwriting(text, display_column, download_key)`
Complete pipeline for text-to-handwriting conversion with UI.

**Parameters:**
- `text` (str): Input text
- `display_column`: Streamlit column for display
- `download_key` (str): Unique key for download button

## 🎯 Best Practices

### For Image Upload
- Use high-contrast images
- Ensure text is clearly visible
- Avoid blurry or distorted images
- Supported formats: PNG, JPG, JPEG, BMP, TIFF

### For Text Input
- Use proper punctuation and formatting
- Long texts will automatically wrap
- Special characters are supported
- Real-time preview available

### Performance Tips
- Smaller font sizes render faster
- Shorter texts process quicker
- High-quality images improve OCR accuracy

## 🐛 Troubleshooting

### Common Issues

**"Font file not found"**
- Ensure `Roy_Handwriting.ttf` is in the same directory
- Check file permissions

**"Tesseract not found"**
- Install Tesseract OCR
- Update the path in `app.py`

**"No text extracted"**
- Use clearer images
- Ensure good contrast
- Try different image formats

**"App won't start"**
- Check Python version (3.7+)
- Install all requirements
- Verify Streamlit installation

### Error Messages
- Check the console for detailed error logs
- Ensure all dependencies are installed
- Verify file paths and permissions

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📄 License

This project is open source. Feel free to use, modify, and distribute.

## 🙏 Acknowledgments

- **Tesseract OCR** for text recognition
- **Streamlit** for the web framework
- **Pillow** for image processing
- Custom font for the handwriting style

---

**Made with ❤️ using Streamlit and Python**

*Transform your digital text into beautiful handwritten memories!* ✨