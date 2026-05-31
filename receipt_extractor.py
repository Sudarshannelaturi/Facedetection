import pytesseract
from PIL import Image, ImageFilter, ImageOps, ImageEnhance
import re
import os
import sys

# Configuration
# Update this path if Tesseract is installed elsewhere
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

image_path = r"C:\Users\sudar\Downloads\IMG_20200223_132821.jpg"
def extract_receipt_items(image_path):
    """
    Extracts items and prices from a receipt image using Tesseract OCR.
    Shows the process by saving intermediate images.
    """
    print(f"Processing: {image_path}")

    if not os.path.exists(image_path):
        print(f"Error: File not found at {image_path}")
        return

    try:
        # Step 1: Load Image
        img = Image.open(image_path)
        print("Step 1: Image loaded.")
        
        # Step 2: Preprocessing
        # Convert to grayscale
        gray = img.convert('L')
        gray.save('debug_1_grayscale.jpg')
        print("Step 2a: Converted to grayscale (saved debug_1_grayscale.jpg)")

        # Thresholding (Binarization)
        # Trying to use the grayscale image directly first as Tesseract handles it well.
        # If that fails, we can try adaptive thresholding.
        # Let's save the grayscale as the processed image for this attempt.
        processed_img = gray
        # processed_img = gray.point(lambda x: 0 if x < threshold_value else 255, '1')
        
        # Optional: enhance contrast
        enhancer = ImageEnhance.Contrast(processed_img)
        processed_img = enhancer.enhance(2.0)
        
        processed_img.save('debug_2_contrast.jpg')
        print("Step 2b: Enhanced contrast (saved debug_2_contrast.jpg)")

        # Noise Reduction (Median Filter)
        # Helps remove salt-and-pepper noise common in scans/photos
        # processed_img = processed_img.filter(ImageFilter.MedianFilter(size=3))
        # processed_img.save('debug_3_denoised.jpg')
        # print("Step 2c: Applied noise reduction (saved debug_3_denoised.jpg)")

        # Orientation Detection and Correction
        try:
            print("Step 2c: Detecting orientation...")
            osd = pytesseract.image_to_osd(processed_img)
            rotation = int(re.search(r'(?<=Rotate: )\d+', osd).group(0))
            print(f"Detected rotation: {rotation}")
            
            if rotation != 0:
                processed_img = processed_img.rotate(-rotation, expand=True)
                processed_img.save('debug_3_rotated.jpg')
                print(f"Step 2d: Rotated image by {-rotation} degrees (saved debug_3_rotated.jpg)")
            else:
                print("Step 2d: No rotation needed.")
        except Exception as e:
            print(f"Warning: Orientation detection failed ({e}). Skipping rotation.")

        # Step 3: OCR
        print("Step 3: Running Tesseract OCR...")
        # --psm 6 assumes a single uniform block of text. 
        # --psm 4 (Single column of variable sizes) might also work.
        custom_config = r'--psm 6' 
        text = pytesseract.image_to_string(processed_img, config=custom_config)
        
        print("-" * 40)
        print("Raw OCR Output:")
        print("-" * 40)
        print(text)
        print("-" * 40)

        # Step 4: Parsing
        print("Step 4: Parsing items...")
        items = []
        
        # Regex explanation:
        # ^: Start of line (optional, removed to be flexible)
        # (.+?): Match item name (non-greedy)
        # \s+: Match one or more spaces
        # \$?: Optional dollar sign
        # (\d+\.\d{2}): Match price (digits, dot, 2 decimals)
        # We allow some flexibility for OCR errors (like commas instead of dots, though we target dots first)
        
        # Common receipt line pattern: "Item Name   12.34"
        pattern = re.compile(r'(.+?)\s+\$?(\d+\.\d{2})')

        lines = text.split('\n')
        for line in lines:
            line = line.strip()
            if not line:
                continue
                
            match = pattern.search(line)
            if match:
                # Filter out likely false positives (too short, or just numbers)
                name = match.group(1).strip()
                price = match.group(2).strip()
                
                # Heuristic: Item name usually has letters
                if re.search(r'[a-zA-Z]', name) and len(name) > 2:
                    # Filter out common non-item keywords
                    skip_keywords = ['subtotal', 'total', 'tax', 'change', 'cash', 'eftpos', 'amount', 'balance']
                    if any(keyword in name.lower() for keyword in skip_keywords):
                        continue
                        
                    items.append({'name': name, 'price': price})

        # Step 5: Output
        if items:
            print("\nExtracted Items:")
            print(f"{'Item':<30} | {'Price':>10}")
            print("-" * 45)
            for item in items:
                print(f"{item['name']:<30} | {item['price']:>10}")
        else:
            print("\nNo items extracted. The regex might need adjustment or the OCR quality is low.")
            print("Check the debug images to see if the text is clear.")

    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    # Default path from user request
    # Note: If this file is in Downloads and not accessible, user might need to move it.
    # We try the absolute path first.
    target_image = r"C:\Users\sudar\Downloads\IMG_20200223_132821.jpg"
    
    # Check if a command line argument is provided
    if len(sys.argv) > 1:
        target_image = sys.argv[1]

    extract_receipt_items(target_image)
