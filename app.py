from flask import Flask, render_template
import requests

app = Flask(__name__)

# Shopify API credentials
SHOPIFY_API_KEY = "your_api_key"
SHOPIFY_ACCESS_TOKEN = "your_access_token"
SHOP_NAME = "your_shop_name"  # e.g. "my-test-store" (without .myshopify.com)

# Base URL for Shopify Admin REST API
SHOPIFY_API_BASE_URL = f"https://{SHOP_NAME}.myshopify.com/admin/api/2023-01"


@app.route("/")
def index():
    # Set the API endpoint
    endpoint = f"{SHOPIFY_API_BASE_URL}/products.json"

    headers = {
        "Content-Type": "application/json",
        "X-Shopify-Access-Token": SHOPIFY_ACCESS_TOKEN
    }

    response = requests.get(endpoint, headers=headers)

    if response.status_code != 200:
        return f"Error: {response.status_code}, {response.text}"

    products = response.json().get("products", [])

    # Prepare inventory data: product title, variant title, SKU, inventory qty
    inventory_data = []
    for product in products:
        for variant in product.get("variants", []):
            inventory_data.append({
                "product_title": product.get("title"),
                "variant_title": variant.get("title") or "Default",
                "sku": variant.get("sku"),
                "inventory_quantity": variant.get("inventory_quantity"),
            })

    return render_template("index.html", inventory=inventory_data)


if __name__ == "__main__":
    app.run(debug=True)
