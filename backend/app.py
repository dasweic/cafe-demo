from flask import Flask, jsonify

# =====================================
# BROWN BERRIES - FLASK BACKEND
# =====================================

app = Flask(__name__)


# =====================================
# DISH DATA
# =====================================

dishes = [

    {
        "id": 1,
        "name": "Classic Cappuccino",
        "description": "Rich espresso with perfectly steamed milk and a smooth foam finish.",
        "price": 149,
        "category": "coffee",
        "image": "https://images.unsplash.com/photo-1509042239860-f550ce710b93?w=700"
    },

    {
        "id": 2,
        "name": "Classic Americano",
        "description": "A bold espresso blended with hot water for a smooth coffee experience.",
        "price": 119,
        "category": "coffee",
        "image": "https://images.unsplash.com/photo-1510707577719-ae7c14805e3a?w=700"
    },

    {
        "id": 3,
        "name": "Fresh Fruit Cooler",
        "description": "A refreshing chilled drink made with fruity flavours.",
        "price": 129,
        "category": "beverages",
        "image": "https://images.unsplash.com/photo-1544145945-f90425340c7e?w=700"
    },

    {
        "id": 4,
        "name": "Chocolate Shake",
        "description": "Creamy chocolate milkshake topped with delicious chocolate.",
        "price": 159,
        "category": "beverages",
        "image": "https://images.unsplash.com/photo-1572490122747-3968b75cc699?w=700"
    },

    {
        "id": 5,
        "name": "Butter Croissant",
        "description": "Golden, flaky and freshly baked buttery croissant.",
        "price": 129,
        "category": "snacks",
        "image": "https://images.unsplash.com/photo-1555507036-ab1f4038808a?w=700"
    },

    {
        "id": 6,
        "name": "Grilled Sandwich",
        "description": "Crispy toasted bread filled with fresh vegetables and cheese.",
        "price": 149,
        "category": "snacks",
        "image": "https://images.unsplash.com/photo-1528735602780-2552fd46c7af?w=700"
    },

    {
        "id": 7,
        "name": "Chocolate Cake",
        "description": "Soft chocolate layers with a rich and creamy finish.",
        "price": 179,
        "category": "desserts",
        "image": "https://images.unsplash.com/photo-1578985545062-69928b1d9587?w=700"
    },

    {
        "id": 8,
        "name": "Berry Cream Dessert",
        "description": "A delightful creamy dessert with fresh berry flavours.",
        "price": 169,
        "category": "desserts",
        "image": "https://images.unsplash.com/photo-1488477181946-6428a0291777?w=700"
    },

    {
        "id": 9,
        "name": "White Sauce Pasta",
        "description": "Creamy pasta prepared with a delicious white sauce.",
        "price": 229,
        "category": "main-course",
        "image": "https://images.unsplash.com/photo-1473093295043-cdd812d0e601?w=700"
    },

    {
        "id": 10,
        "name": "Fresh Garden Bowl",
        "description": "A wholesome bowl with fresh vegetables and delicious flavours.",
        "price": 199,
        "category": "main-course",
        "image": "https://images.unsplash.com/photo-1546069901-ba9599a7e63c?w=700"
    }

]


# =====================================
# CORS CONFIGURATION
# =====================================

@app.after_request
def add_cors_headers(response):

    response.headers["Access-Control-Allow-Origin"] = "*"

    response.headers["Access-Control-Allow-Methods"] = "GET, OPTIONS"

    response.headers["Access-Control-Allow-Headers"] = "Content-Type"

    return response


# =====================================
# HEALTH CHECK API
# =====================================

@app.route("/api/health", methods=["GET"])
def health():

    return jsonify({

        "status": "success",

        "message": "Brown Berries backend is running!",

        "backend": "Flask"

    })


# =====================================
# GET ALL DISHES API
# =====================================

@app.route("/api/dishes", methods=["GET"])
def get_dishes():

    return jsonify({

        "status": "success",

        "total": len(dishes),

        "dishes": dishes

    })


# =====================================
# HOME ROUTE
# =====================================

@app.route("/", methods=["GET"])
def home():

    return jsonify({

        "message": "Welcome to Brown Berries API",

        "available_endpoints": [

            "/api/health",

            "/api/dishes"

        ]

    })


# =====================================
# RUN SERVER
# =====================================

if __name__ == "__main__":

    app.run(

        host="127.0.0.1",

        port=5000,

        debug=True

    )