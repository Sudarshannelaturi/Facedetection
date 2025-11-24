from PIL import image
import pytesseract

img =  image.open('C:\Users\sudar\Downloads\PXL_20250109_090721016.jpg')
text = pytesseract.image_to_string(img)
print(text)

