from flask import Flask, request, jsonify, render_template, session, redirect, url_for
from datetime import datetime
import uuid

app = Flask(__name__)
app.secret_key = "your-secret-key-change-in-production"

# ==================== IN-MEMORY DATA STRUCTURES ====================

# Store registered users
users = {
    "demo_user": {"password": "demo123", "email": "demo@example.com"},
    "john": {"password": "john123", "email": "john@example.com"}
}

# Predefined products (prices in INR)
products = [
    {"id": 1, "name": "Gaming Laptop", "price": 79999, "description": "High-performance laptop for gaming and work", "image": "https://images.unsplash.com/photo-1588675521123-456cdc38e58c?w=300&h=300&fit=crop"},
    {"id": 2, "name": "Wireless Mouse", "price": 2499, "description": "Ergonomic wireless mouse", "image": "https://images.unsplash.com/photo-1527814050087-3793815479db?w=300&h=300&fit=crop"},
    {"id": 3, "name": "Mechanical Keyboard", "price": 6999, "description": "RGB mechanical keyboard with Blue switches", "image": "https://images.unsplash.com/photo-1587829191301-4b47ecbe4198?w=300&h=300&fit=crop"},
    {"id": 4, "name": "4K Monitor", "price": 24999, "description": "4K IPS display 27-inch monitor", "image": "https://images.unsplash.com/photo-1593642632823-8f785ba67e45?w=300&h=300&fit=crop"},
    {"id": 5, "name": "USB-C Cable", "price": 999, "description": "Fast charging cable (3m)", "image": "https://images.unsplash.com/photo-1625948515291-69613efd103f?w=300&h=300&fit=crop"},
    {"id": 6, "name": "Webcam 1080p", "price": 3499, "description": "Full HD webcam with mic", "image": "https://images.unsplash.com/photo-1598866594822-8d4d1d67f8b7?w=300&h=300&fit=crop"},
    {"id": 7, "name": "Headphones", "price": 8999, "description": "Wireless noise-canceling headphones", "image": "https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=300&h=300&fit=crop"},
    {"id": 8, "name": "USB Hub", "price": 1499, "description": "7-port USB 3.0 hub", "image": "https://images.unsplash.com/photo-1625948515291-69613efd103f?w=300&h=300&fit=crop"},
    {"id": 9, "name": "Desk Lamp", "price": 2999, "description": "LED desk lamp with USB charging", "image": "https://images.unsplash.com/photo-1565636192335-14c46fa1120d?w=300&h=300&fit=crop"},
    {"id": 10, "name": "Phone Stand", "price": 599, "description": "Adjustable phone holder for desk", "image": "https://images.unsplash.com/photo-1609034227505-5876f6aa4e90?w=300&h=300&fit=crop"}
]

# Store user sessions (current logged-in user)
sessions = {}

# Store shopping carts per user
carts = {}


# ==================== HELPER FUNCTIONS ====================

def log_request(method, endpoint, message):
    """Simple logging function"""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"[{timestamp}] {method} {endpoint} - {message}")


def get_current_user():
    """Extract current user from request headers"""
    return request.headers.get("X-User")


# ==================== ROUTES ====================

@app.route("/", methods=["GET"])
def home():
    """Home page"""
    log_request("GET", "/", "Home page accessed")
    session_user = session.get("username")
    featured_products = products[:4]  # Show first 4 products as featured
    return render_template("index.html", session_user=session_user, featured_products=featured_products)


@app.route("/register", methods=["GET"])
def register_page():
    """Register page"""
    if session.get("username"):
        return redirect("/")
    return render_template("register.html")


@app.route("/api/register", methods=["POST"])
def register():
    """Register a new user"""
    data = request.get_json()
    
    if not data or not data.get("username") or not data.get("password") or not data.get("email"):
        log_request("POST", "/api/register", "Missing required fields")
        return jsonify({"error": "Missing username, password, or email"}), 400
    
    username = data.get("username")
    password = data.get("password")
    email = data.get("email")
    
    if username in users:
        log_request("POST", "/api/register", f"Registration failed - user {username} already exists")
        return jsonify({"error": "Username already exists"}), 409
    
    # Register user
    users[username] = {"password": password, "email": email}
    log_request("POST", "/api/register", f"User {username} registered successfully")
    
    return jsonify({
        "message": "User registered successfully",
        "username": username,
        "email": email
    }), 201


@app.route("/login", methods=["GET"])
def login_page():
    """Login page"""
    if session.get("username"):
        return redirect("/")
    return render_template("login.html")


@app.route("/api/login", methods=["POST"])
def login():
    """Login user"""
    data = request.get_json()
    
    if not data or not data.get("username") or not data.get("password"):
        log_request("POST", "/api/login", "Missing username or password")
        return jsonify({"error": "Missing username or password"}), 400
    
    username = data.get("username")
    password = data.get("password")
    
    # Validate credentials
    if username not in users or users[username]["password"] != password:
        log_request("POST", "/api/login", f"Login failed for {username}")
        return jsonify({"error": "Invalid username or password"}), 401
    
    # Create session
    sessions[username] = {"logged_in": True, "timestamp": datetime.now().isoformat()}
    # Initialize empty cart
    carts[username] = []
    session["username"] = username
    
    log_request("POST", "/api/login", f"User {username} logged in successfully")
    
    return jsonify({
        "message": "Login successful",
        "username": username,
        "session_token": f"session_{username}_{datetime.now().timestamp()}",
        "note": "User is now logged in"
    }), 200


@app.route("/products", methods=["GET"])
def get_products():
    """Get all products"""
    log_request("GET", "/products", f"Fetching all {len(products)} products")
    return jsonify({
        "total_products": len(products),
        "products": products
    }), 200


@app.route("/shop", methods=["GET"])
def shop():
    """Shop page"""
    log_request("GET", "/shop", "Shop page accessed")
    session_user = session.get("username")
    return render_template("shop.html", products=products, session_user=session_user)


@app.route("/cart/add", methods=["POST"])
def cart_add_page():
    """Add product to cart - page route"""
    current_user = get_current_user()
    
    if not current_user:
        return redirect("/login")
    
    return add_to_cart_api()


@app.route("/api/cart/add", methods=["POST"])
def add_to_cart_api():
    """Add product to cart - API endpoint"""
    current_user = get_current_user()
    
    if not current_user:
        log_request("POST", "/api/cart/add", "No user specified in X-User header")
        return jsonify({"error": "Please login first. Use X-User header with your username"}), 401
    
    if current_user not in sessions or not sessions[current_user].get("logged_in"):
        log_request("POST", "/api/cart/add", f"User {current_user} not logged in")
        return jsonify({"error": "User not logged in"}), 401
    
    data = request.get_json()
    
    if not data or not data.get("product_id") or not data.get("quantity"):
        log_request("POST", "/api/cart/add", "Missing product_id or quantity")
        return jsonify({"error": "Missing product_id or quantity"}), 400
    
    product_id = data.get("product_id")
    quantity = data.get("quantity")
    
    # Validate product exists
    product = next((p for p in products if p["id"] == product_id), None)
    if not product:
        log_request("POST", "/api/cart/add", f"Product {product_id} not found")
        return jsonify({"error": f"Product with id {product_id} not found"}), 404
    
    # Validate quantity
    if not isinstance(quantity, int) or quantity <= 0:
        log_request("POST", "/api/cart/add", "Invalid quantity")
        return jsonify({"error": "Quantity must be a positive integer"}), 400
    
    # Add to cart
    cart_item = {
        "product_id": product_id,
        "product_name": product["name"],
        "price": product["price"],
        "quantity": quantity,
        "subtotal": product["price"] * quantity
    }
    
    carts[current_user].append(cart_item)
    
    log_request("POST", "/api/cart/add", f"User {current_user} added {quantity} x {product['name']} to cart")
    
    return jsonify({
        "message": "Product added to cart",
        "item": cart_item,
        "item_count": len(carts[current_user]),
        "cart_total": sum(item["subtotal"] for item in carts[current_user])
    }), 200


@app.route("/cart", methods=["GET"])
def view_cart():
    """View shopping cart - page"""
    current_user = session.get("username")
    
    if not current_user:
        return redirect("/login")
    
    log_request("GET", "/cart", f"User {current_user} viewing cart")
    
    cart = carts.get(current_user, [])
    cart_total = sum(item["subtotal"] for item in cart)
    
    return render_template("cart.html", cart_items=cart, cart_total=cart_total, session_user=current_user)


@app.route("/api/payment", methods=["POST"])
def process_payment():
    """Mock payment endpoint"""
    current_user = get_current_user() or session.get("username")
    
    if not current_user:
        log_request("POST", "/api/payment", "No user specified")
        return jsonify({"error": "Please login first"}), 401
    
    if current_user not in sessions or not sessions[current_user].get("logged_in"):
        if current_user not in carts:
            carts[current_user] = []
    
    cart = carts.get(current_user, [])
    
    if not cart:
        log_request("POST", "/api/payment", f"User {current_user} attempted payment with empty cart")
        return jsonify({"error": "Cart is empty"}), 400
    
    total_amount = sum(item["subtotal"] for item in cart)
    
    # Mock payment - always succeeds
    transaction_id = f"TXN_{current_user}_{int(datetime.now().timestamp())}"
    
    log_request("POST", "/api/payment", f"Payment processed for {current_user} - Amount: ₹{total_amount} - TXN: {transaction_id}")
    
    # Clear cart after successful payment
    carts[current_user] = []
    
    return jsonify({
        "message": "Payment successful",
        "transaction_id": transaction_id,
        "username": current_user,
        "amount": total_amount,
        "status": "completed",
        "timestamp": datetime.now().isoformat()
    }), 200


@app.route("/logout", methods=["POST", "GET"])
def logout():
    """Logout user"""
    current_user = session.get("username") or get_current_user()
    
    if not current_user:
        log_request("POST/GET", "/logout", "No user to logout")
        if request.method == "POST" and request.accept_mimetypes.get('application/json'):
            return jsonify({"error": "No user to logout"}), 400
        return redirect("/")
    
    if current_user in sessions:
        del sessions[current_user]
    
    session.clear()
    
    log_request("POST/GET", "/logout", f"User {current_user} logged out")
    
    if request.method == "POST" and request.accept_mimetypes.get('application/json'):
        return jsonify({"message": f"User {current_user} logged out successfully"}), 200
    
    return redirect("/")


# ==================== ERROR HANDLERS ====================

@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    log_request("ANY", "UNKNOWN", "Route not found")
    return jsonify({"error": "Endpoint not found"}), 404


@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    log_request("ANY", "UNKNOWN", f"Server error: {str(error)}")
    return jsonify({"error": "Internal server error"}), 500


# ==================== MAIN ====================

if __name__ == "__main__":
    print("=" * 60)
    print("E-COMMERCE API STARTING")
    print("=" * 60)
    print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] Server running on http://localhost:5000")
    print("\nQuick Start:")
    print("1. Register: POST /register")
    print("2. Login: POST /login")
    print("3. View Products: GET /products")
    print("4. Add to Cart: POST /cart/add")
    print("5. View Cart: GET /cart")
    print("6. Process Payment: POST /payment")
    print("\nNote: Use 'X-User' header with username for authenticated endpoints")
    print("=" * 60)
    app.run(debug=True, host="0.0.0.0", port=5000)
