# Pricing & Promotion Optimization AI
import cv2
import pytesseract
import pandas as pd

skus = {
    "Coke 500ml": {"promo": True, "price_range": (1.5, 2.0)},
    "Pepsi 500ml": {"promo": False, "price_range": (1.4, 2.0)},
    "Lays Classic": {"promo": True, "price_range": (2.0, 2.5)},
}

def extract_prices(image_path):
    image = cv2.imread(image_path)
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    text = pytesseract.image_to_string(gray)
    lines = text.split('\n')

    data = []
    for line in lines:
        for sku in skus.keys():
            if sku.lower() in line.lower():
                import re
                price_match = re.findall(r'\d+\.\d+', line)
                price = float(price_match[0]) if price_match else None
                promo_flag = skus[sku]['promo']
                suggestion = "Increase promo visibility" if promo_flag else "Consider promo for competitive pricing"
                data.append({
                    "SKU": sku,
                    "Detected Price": price,
                    "Promo Active": promo_flag,
                    "Suggested Action": suggestion
                })
    df = pd.DataFrame(data)
    return df

if __name__ == "__main__":
    df = extract_prices('images/example_store_shelf.jpg')
    print(df)
    df.to_csv('outputs/pricing_promo_suggestions.csv', index=False)
