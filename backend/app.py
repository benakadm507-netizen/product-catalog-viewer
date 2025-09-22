from flask import Flask, jsonify

app = Flask(__name__)

# Mock product data
products = {
    "123456": {
        "id": "123456",
        "name": "Cool T-Shirt",
        "description": "A very cool T-Shirt.",
        "variants": [
            {
                "color": "Red",
                "size": "S",
                "images": ["red1.jpg", "red2.jpg"],
                "pricing": [
                    {"min_qty": 1, "max_qty": 10, "unit_price": 20},
                    {"min_qty": 11, "max_qty": 50, "unit_price": 18}
                ],
                "shipping": {"weight": "200g", "items_per_package": 1, "dimensions": "10x8x2"}
            },
            {
                "color": "Blue",
                "size": "M",
                "images": ["blue1.jpg", "blue2.jpg"],
                "pricing": [
                    {"min_qty": 1, "max_qty": 10, "unit_price": 22},
                    {"min_qty": 11, "max_qty": 50, "unit_price": 20}
                ],
                "shipping": {"weight": "220g", "items_per_package": 1, "dimensions": "10x8x2"}
            }
        ]
    }
}

@app.route("/api/products/<product_id>")
def get_product(product_id):
    product = products.get(product_id)
    if product:
        return jsonify(product)
    else:
        return jsonify({"error": "Product not found"}), 404

if __name__ == "__main__":
    app.run(debug=True)
