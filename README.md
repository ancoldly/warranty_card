# Warranty Card Generator

A small Streamlit app that lets a phone shop fill in a form and download a ready-to-print sales and warranty document in Word format. The interface is in Vietnamese.

## Features

- Captures customer and product details
- Calculates the total as price × quantity − discount + VAT
- Stamps the document with the current time in Vietnam
- Fills in a Word template and names the download after the customer's phone number

## Getting started

You need Python 3.11 or a compatible version.

```bash
git clone https://github.com/ancoldly/warranty_card.git
cd warranty_card
python3 -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

Open `http://localhost:8501`. The repository also includes a dev container for GitHub Codespaces.

## Customising the template

Edit `template_with_placeholders.docx` in Word to change the shop details, layout or warranty terms. Keep the placeholders you need:

| Placeholder | Value |
| --- | --- |
| `{{date}}` | Date and time of issue |
| `{{customer}}`, `{{phone}}`, `{{address}}` | Customer details |
| `{{stt}}` | Line number, always 1 |
| `{{ info_product \| nl2br }}` | Product description |
| `{{quantity}}`, `{{price}}` | Quantity and unit price |
| `{{discount}}`, `{{vat}}`, `{{total}}` | Discount, VAT and amount due |

Each document holds one product line.

## Built with

Streamlit, docxtpl, python-docx and pytz
