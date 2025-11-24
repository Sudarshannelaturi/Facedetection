# # from PIL import Image
# from PIL import Image, ImageEnhance, ImageFilter
# import pytesseract
# import re
# pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'
 
# img =  Image.open('C:/Users/sudar/Downloads/test.jpg')
# gray = img.convert('L')                    # Grayscale
# bw = gray.point(lambda x: 0 if x < 180 else 255, '1')  # Simple threshold
# bw = bw.filter(ImageFilter.MedianFilter()) # Reduce noise

# text = pytesseract.image_to_string(bw, config='--psm 6')
# print(text)
# # print(text)

# # Remove excessive whitespace, blank lines, and non-printable characters
# # cleaned_text = '\n'.join(
# #     [line.strip() for line in text.splitlines() if line.strip()]
# # )
# # cleaned_text = re.sub(r'[^\x20-\x7E\n]', '', cleaned_text)  # Remove non-ASCII if needed

# # print(cleaned_text)
# text = pytesseract.image_to_string(gray, config='--psm 6')
# print(text)
from PIL import Image, ImageFilter
import pytesseract
import re

# Path to your Tesseract executable (edit if needed)
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

# Load image
img = Image.open('C:/Users/sudar/Downloads/IMG_20200223_132821.jpg')

# Step 1: Preprocessing
gray = img.convert('L')  # Grayscale
bw = gray.point(lambda x: 0 if x < 160 else 255, '1')  # Binarize at threshold 160
bw = bw.filter(ImageFilter.MedianFilter())  # Reduce noise

# You can crop only receipt region for better focus (edit the numbers as needed)
# Example crop: cropped = bw.crop((50, 100, 400, 1800))
# For now, use the whole binarized image:
preprocessed_img = bw

# Step 2: OCR
text = pytesseract.image_to_string(preprocessed_img, config='--psm 6')

# Step 3: Extract item lines with a simple regex (tweak as needed for your receipt style)
pattern = r'([A-Za-z0-9 &/.,-]+)\s+\$?(\d{1,4}\.\d{2})'
items = []
for line in text.split('\n'):
    match = re.search(pattern, line)
    if match:
        name = match.group(1).strip()
        price = match.group(2).strip()
        items.append({'item': name, 'price': price})

# Step 4: Print results
if items:
    print("\nExtracted Items:")
    for item in items:
        print(f"- {item['item']}: ${item['price']}")
else:
    print("No item lines found. Try cropping the image or adjusting the pattern.")

print(text)
# Optional: Save improved OCR text for troubleshooting
# with open('receipt_ocr_output.txt', 'w') as f:
#     f.write(text)
