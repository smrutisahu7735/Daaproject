import pytesseract
import cv2
import numpy as np
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

def get_digit(cell):
    h, w = cell.shape

    # Crop inside cell to avoid borders
    cell = cell[10:h-10, 10:w-10]

    # Threshold
    thresh = cv2.threshold(cell, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)[1]

    # Use Tesseract OCR
    text = pytesseract.image_to_string(thresh, config="--psm 10 -c tessedit_char_whitelist=123456789")

    try:
        return int(text.strip())
    except:
        return 0