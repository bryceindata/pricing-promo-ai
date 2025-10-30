# Pricing & Promotion Optimization AI

This GitHub repository provides a prototype for analyzing store shelf images to extract SKU prices, identify promotions, and provide action suggestions to optimize sales.

## Repository Structure
```
pricing-promo-ai/
├── images/                 # Example shelf images
│   └── example_store_shelf.jpg
├── scripts/
│   └── pricing_promo_image_ai.py  # Main script
├── outputs/
│   └── pricing_promo_suggestions.csv  # Sample output
├── requirements.txt        # Python dependencies
└── README.md
```

## Installation
```bash
git clone <repo-url>
cd pricing-promo-ai
pip install -r requirements.txt
```

## Usage
```bash
python scripts/pricing_promo_image_ai.py
```

- Outputs a CSV in `outputs/` with columns:
  - SKU
  - Detected Price
  - Promo Active (True/False)
  - Suggested Action

## Notes
- Tesseract OCR must be installed: https://github.com/tesseract-ocr/tesseract
- Prototype only. Production version requires SKU database and enhanced models.
