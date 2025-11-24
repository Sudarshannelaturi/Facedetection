from PIL import Image
import pytesseract
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'
 
img =  Image.open('C:/Users/sudar/Downloads/PXL_20250109_090721016.jpg')
text = pytesseract.image_to_string(img)
print(text)

