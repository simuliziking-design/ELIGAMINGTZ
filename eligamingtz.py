from flask import Flask, render_template_string, request, redirect, url_for, session, flash
import uuid

app = Flask(__name__)
app.secret_key = "change-this-secret-key"

# =========================
# DEMO DATA
# =========================
products = [
    {
        "id": "1",
        "name": "GTA V Premium Account",
        "category": "Accounts",
        "price": 25000,
        "image": "https://images.unsplash.com/photo-1542751371-adc38448a05e?auto=format&fit=crop&w=1200&q=80",
        "description": "Premium GTA V online account with extra bonuses, secure delivery, and fast support."
    },
    {
        "id": "2",
        "name": "ETS2 Mods Pack Pro",
        "category": "Mods",
        "price": 15000,
        "image": "https://images.unsplash.com/photo-1511512578047-dfb367046420?auto=format&fit=crop&w=1200&q=80",
        "description": "High-quality ETS2 mods pack including trucks, graphics, sounds, and map enhancements."
    },
    {
        "id": "3",
        "name": "FC 25 Coins Bundle",
        "category": "Top-up",
        "price": 10000,
        "image": "https://images.unsplash.com/photo-1493711662062-fa541adb3fc8?auto=format&fit=crop&w=1200&q=80",
        "description": "Fast FC 25 coins delivery for your ultimate team experience."
    },
    {
        "id": "4",
        "name": "Minecraft Java Account",
        "category": "Accounts",
        "price": 20000,
        "image": "https://images.unsplash.com/photo-1603481546238-487240415921?auto=format&fit=crop&w=1200&q=80",
        "description": "Minecraft Java edition account ready for multiplayer and premium gameplay."
    },
    {
        "id": "5",
        "name": "BeamNG Drive Pack",
        "category": "Games",
        "price": 18000,
        "image": "https://images.unsplash.com/photo-1503376780353-7e6692767b70?auto=format&fit=crop&w=1200&q=80",
        "description": "Enjoy realistic driving physics with BeamNG Drive digital access."
    },
    {
        "id": "6",
        "name": "Custom Game Maps Bundle",
        "category": "Maps",
        "price": 12000,
        "image": "https://images.unsplash.com/photo-1550745165-9bc0b252726f?auto=format&fit=crop&w=1200&q=80",
        "description": "Exclusive custom maps bundle for selected driving and simulation games."
    }
]

orders = []

# =========================
# BASE TEMPLATE
# =========================
base_template = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{{ title }}</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            font-family: Arial, sans-serif;
            background: linear-gradient(135deg, #090d1a, #0f172a, #111827);
            color: #ffffff;
            min-height: 100vh;
        }

        a {
            text-decoration: none;
            color: inherit;
        }

        .container {
            width: 92%;
            max-width: 1200px;
            margin: auto;
        }

        .navbar {
            position: sticky;
            top: 0;
            z-index: 1000;
            background: rgba(10, 15, 30, 0.9);
            backdrop-filter: blur(10px);
            border-bottom: 1px solid rgba(255,255,255,0.08);
        }

        .nav-inner {
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 18px 0;
        }

        .logo {
            font-size: 24px;
            font-weight: 800;
            letter-spacing: 1px;
            color: #60a5fa;
        }

        .nav-links {
            display: flex;
            gap: 18px;
            align-items: center;
            flex-wrap: wrap;
        }

        .nav-links a {
            color: #dbeafe;
            font-weight: 600;
            transition: 0.3s;
        }

        .nav-links a:hover {
            color: #60a5fa;
        }

        .cart-badge {
            background: #2563eb;
            padding: 6px 12px;
            border-radius: 999px;
            color: white;
        }

        .hero {
            padding: 90px 0 60px;
            text-align: center;
        }

        .hero h1 {
            font-size: 52px;
            line-height: 1.1;
            margin-bottom: 18px;
        }

        .hero p {
            max-width: 700px;
            margin: 0 auto 30px;
            color: #cbd5e1;
            font-size: 18px;
            line-height: 1.7;
        }

        .btn {
            display: inline-block;
            padding: 14px 24px;
            border-radius: 14px;
            border: none;
            cursor: pointer;
            font-weight: 700;
            transition: 0.3s;
        }

        .btn-primary {
            background: linear-gradient(90deg, #2563eb, #3b82f6);
            color: white;
            box-shadow: 0 10px 25px rgba(37, 99, 235, 0.35);
        }

        .btn-primary:hover {
            transform: translateY(-2px);
        }

        .btn-secondary {
            background: rgba(255,255,255,0.08);
            color: white;
            border: 1px solid rgba(255,255,255,0.1);
        }

        .section {
            padding: 40px 0 70px;
        }

        .section-title {
            font-size: 32px;
            margin-bottom: 24px;
        }

        .grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 22px;
        }

        .card {
            background: rgba(255,255,255,0.05);
            border: 1px solid rgba(255,255,255,0.08);
            border-radius: 22px;
            overflow: hidden;
            box-shadow: 0 10px 30px rgba(0,0,0,0.25);
            transition: 0.3s;
        }

        .card:hover {
            transform: translateY(-6px);
        }

        .card img {
            width: 100%;
            height: 190px;
            object-fit: cover;
            display: block;
        }

        .card-body {
            padding: 18px;
        }

        .badge {
            display: inline-block;
            padding: 7px 12px;
            border-radius: 999px;
            font-size: 13px;
            background: rgba(96,165,250,0.15);
            color: #93c5fd;
            margin-bottom: 12px;
        }

        .price {
            color: #60a5fa;
            font-weight: 800;
            font-size: 22px;
            margin: 12px 0;
        }

        .muted {
            color: #cbd5e1;
            line-height: 1.6;
        }

        .actions {
            display: flex;
            gap: 10px;
            flex-wrap: wrap;
            margin-top: 16px;
        }

        .search-box, .form-control, select, textarea {
            width: 100%;
            padding: 14px 14px;
            border-radius: 14px;
            border: 1px solid rgba(255,255,255,0.1);
            background: rgba(255,255,255,0.06);
            color: white;
            outline: none;
        }

        option {
            color: black;
        }

        .filters {
            display: grid;
            grid-template-columns: 2fr 1fr 1fr;
            gap: 14px;
            margin-bottom: 28px;
        }

        .product-detail {
            display: grid;
            grid-template-columns: 1.2fr 1fr;
            gap: 28px;
            align-items: start;
        }

        .product-detail img {
            width: 100%;
            border-radius: 22px;
            height: 420px;
            object-fit: cover;
        }

        .cart-item {
            display: grid;
            grid-template-columns: 100px 1fr auto auto;
            gap: 18px;
            align-items: center;
            background: rgba(255,255,255,0.05);
            border-radius: 18px;
            padding: 14px;
            margin-bottom: 16px;
            border: 1px solid rgba(255,255,255,0.08);
        }

        .cart-item img {
            width: 100px;
            height: 80px;
            object-fit: cover;
            border-radius: 12px;
        }

        .summary {
            background: rgba(255,255,255,0.05);
            padding: 22px;
            border-radius: 20px;
            border: 1px solid rgba(255,255,255,0.08);
        }

        .summary-row {
            display: flex;
            justify-content: space-between;
            margin-bottom: 12px;
            color: #dbeafe;
        }

        .flash {
            padding: 14px 16px;
            border-radius: 14px;
            margin: 16px 0;
            background: rgba(37, 99, 235, 0.18);
            border: 1px solid rgba(59,130,246,0.3);
            color: #dbeafe;
        }

        .two-col {
            display: grid;
            grid-template-columns: 1.2fr 0.8fr;
            gap: 24px;
        }

        .admin-table {
            width: 100%;
            border-collapse: collapse;
            margin-top: 20px;
            overflow: hidden;
            border-radius: 16px;
        }

        .admin-table th, .admin-table td {
            padding: 14px;
            border-bottom: 1px solid rgba(255,255,255,0.08);
            text-align: left;
        }

        .footer {
            padding: 28px 0 40px;
            text-align: center;
            color: #94a3b8;
        }

        @media (max-width: 900px) {
            .filters,
            .product-detail,
            .two-col {
                grid-template-columns: 1fr;
            }

            .hero h1 {
                font-size: 36px;
            }

            .cart-item {
                grid-template-columns: 1fr;
            }

            .nav-inner {
                flex-direction: column;
                gap: 14px;
            }
        }
    </style>
</head>
<body>
    <nav class="navbar">
        <div class="container nav-inner">
            <a href="{{ url_for('home') }}" class="logo">GamingTZ Pro</a>
            <div class="nav-links">
                <a href="{{ url_for('home') }}">Home</a>
                <a href="{{ url_for('shop') }}">Shop</a>
                <a href="{{ url_for('about') }}">About</a>
                <a href="{{ url_for('contact') }}">Contact</a>
                <a href="{{ url_for('admin') }}">Admin</a>
                <a href="{{ url_for('cart') }}" class="cart-badge">Cart ({{ cart_count }})</a>
            </div>
        </div>
    </nav>

    <div class="container">
        {% with messages = get_flashed_messages() %}
            {% if messages %}
                {% for msg in messages %}
                    <div class="flash">{{ msg }}</div>
                {% endfor %}
            {% endif %}
        {% endwith %}
    </div>

    {{ content|safe }}

    <footer class="footer">
        <div class="container">
            <p>© 2026 GamingTZ Pro — Modern gaming store built with Flask</p>
        </div>
    </footer>
</body>
</html>
"""

# =========================
# HELPERS
# =========================
def get_cart():
    if "cart" not in session:
        session["cart"] = {}
    return session["cart"]

def cart_count():
    cart = get_cart()
    return sum(cart.values())

def cart_items_with_details():
    cart = get_cart()
    items = []
    total = 0

    for product in products:
        qty = cart.get(product["id"], 0)
        if qty > 0:
            item_total = product["price"] * qty
            total += item_total
            items.append({
                **product,
                "quantity": qty,
                "item_total": item_total
            })

    return items, total

def render_page(title, content):
    return render_template_string(
        base_template,
        title=title,
        content=content,
        cart_count=cart_count()
    )

# =========================
# ROUTES
# =========================
@app.route("/")
def home():
    featured = products[:4]

    content = render_template_string("""
    <section class="hero">
        <div class="container">
            <h1>Buy Games, Mods, Accounts & Top-ups Online</h1>
            <p>
                Welcome to GamingTZ Pro — your premium destination for digital gaming products.
                Get trusted delivery, fast support, and a modern shopping experience.
            </p>
            <div class="actions" style="justify-content:center;">
                <a href="{{ url_for('shop') }}" class="btn btn-primary">Start Shopping</a>
                <a href="{{ url_for('contact') }}" class="btn btn-secondary">Contact Us</a>
            </div>
        </div>
    </section>

    <section class="section">
        <div class="container">
            <h2 class="section-title">Featured Products</h2>
            <div class="grid">
                {% for product in featured %}
                <div class="card">
                    <img src="{{ product.image }}" alt="{{ product.name }}">
                    <div class="card-body">
                        <span class="badge">{{ product.category }}</span>
                        <h3>{{ product.name }}</h3>
                        <p class="muted">{{ product.description[:90] }}...</p>
                        <div class="price">TZS {{ "{:,}".format(product.price) }}</div>
                        <div class="actions">
                            <a href="{{ url_for('product_detail', product_id=product.id) }}" class="btn btn-secondary">View</a>
                            <a href="{{ url_for('add_to_cart', product_id=product.id) }}" class="btn btn-primary">Add to Cart</a>
                        </div>
                    </div>
                </div>
                {% endfor %}
            </div>
        </div>
    </section>

    <section class="section">
        <div class="container">
            <h2 class="section-title">Why Choose Us</h2>
            <div class="grid">
                <div class="card"><div class="card-body"><h3>Fast Delivery</h3><p class="muted">Get your digital product quickly after payment confirmation.</p></div></div>
                <div class="card"><div class="card-body"><h3>Trusted Service</h3><p class="muted">Reliable support and secure handling for your gaming purchases.</p></div></div>
                <div class="card"><div class="card-body"><h3>Modern Experience</h3><p class="muted">Clean premium UI built for gamers on mobile and desktop.</p></div></div>
            </div>
        </div>
    </section>
    """, featured=featured)

    return render_page("GamingTZ Pro", content)

@app.route("/shop")
def shop():
    query = request.args.get("q", "").strip().lower()
    category = request.args.get("category", "").strip()

    filtered = products

    if query:
        filtered = [
            p for p in filtered
            if query in p["name"].lower() or query in p["description"].lower() or query in p["category"].lower()
        ]

    if category:
        filtered = [p for p in filtered if p["category"].lower() == category.lower()]

    categories = sorted(list(set(p["category"] for p in products)))

    content = render_template_string("""
    <section class="section">
        <div class="container">
            <h1 class="section-title">Shop Products</h1>

            <form method="GET" action="{{ url_for('shop') }}" class="filters">
                <input type="text" name="q" class="search-box" placeholder="Search games, mods, accounts..." value="{{ request.args.get('q', '') }}">
                <select name="category">
                    <option value="">All Categories</option>
                    {% for cat in categories %}
                        <option value="{{ cat }}" {% if request.args.get('category') == cat %}selected{% endif %}>{{ cat }}</option>
                    {% endfor %}
                </select>
                <button type="submit" class="btn btn-primary">Search</button>
            </form>

            <div class="grid">
                {% for product in filtered %}
                <div class="card">
                    <img src="{{ product.image }}" alt="{{ product.name }}">
                    <div class="card-body">
                        <span class="badge">{{ product.category }}</span>
                        <h3>{{ product.name }}</h3>
                        <p class="muted">{{ product.description[:90] }}...</p>
                        <div class="price">TZS {{ "{:,}".format(product.price) }}</div>
                        <div class="actions">
                            <a href="{{ url_for('product_detail', product_id=product.id) }}" class="btn btn-secondary">View</a>
                            <a href="{{ url_for('add_to_cart', product_id=product.id) }}" class="btn btn-primary">Add to Cart</a>
                        </div>
                    </div>
                </div>
                {% endfor %}
            </div>

            {% if not filtered %}
                <div style="margin-top:20px;" class="summary">
                    <p>No products found.</p>
                </div>
            {% endif %}
        </div>
    </section>
    """, filtered=filtered, categories=categories, request=request)

    return render_page("Shop", content)

@app.route("/product/<product_id>")
def product_detail(product_id):
    product = next((p for p in products if p["id"] == product_id), None)
    if not product:
        return render_page("Not Found", "<div class='container section'><h1>Product not found</h1></div>"), 404

    content = render_template_string("""
    <section class="section">
        <div class="container">
            <div class="product-detail">
                <div>
                    <img src="{{ product.image }}" alt="{{ product.name }}">
                </div>
                <div class="summary">
                    <span class="badge">{{ product.category }}</span>
                    <h1 style="margin-bottom:14px;">{{ product.name }}</h1>
                    <p class="muted">{{ product.description }}</p>
                    <div class="price">TZS {{ "{:,}".format(product.price) }}</div>
                    <div class="actions">
                        <a href="{{ url_for('add_to_cart', product_id=product.id) }}" class="btn btn-primary">Add to Cart</a>
                        <a href="{{ url_for('shop') }}" class="btn btn-secondary">Back to Shop</a>
                    </div>
                </div>
            </div>
        </div>
    </section>
    """, product=product)

    return render_page(product["name"], content)

@app.route("/add-to-cart/<product_id>")
def add_to_cart(product_id):
    product = next((p for p in products if p["id"] == product_id), None)
    if not product:
        flash("Product not found.")
        return redirect(url_for("shop"))

    cart = get_cart()
    cart[product_id] = cart.get(product_id, 0) + 1
    session["cart"] = cart
    session.modified = True

    flash(f"{product['name']} added to cart.")
    return redirect(request.referrer or url_for("shop"))

@app.route("/remove-from-cart/<product_id>")
def remove_from_cart(product_id):
    cart = get_cart()
    if product_id in cart:
        del cart[product_id]
        session["cart"] = cart
        session.modified = True
        flash("Item removed from cart.")
    return redirect(url_for("cart"))

@app.route("/cart")
def cart():
    items, total = cart_items_with_details()

    content = render_template_string("""
    <section class="section">
        <div class="container">
            <h1 class="section-title">Your Cart</h1>

            {% if items %}
                <div class="two-col">
                    <div>
                        {% for item in items %}
                        <div class="cart-item">
                            <img src="{{ item.image }}" alt="{{ item.name }}">
                            <div>
                                <h3>{{ item.name }}</h3>
                                <p class="muted">{{ item.category }}</p>
                                <p class="muted">Quantity: {{ item.quantity }}</p>
                            </div>
                            <div class="price">TZS {{ "{:,}".format(item.item_total) }}</div>
                            <div>
                                <a href="{{ url_for('remove_from_cart', product_id=item.id) }}" class="btn btn-secondary">Remove</a>
                            </div>
                        </div>
                        {% endfor %}
                    </div>

                    <div class="summary">
                        <h3 style="margin-bottom:16px;">Order Summary</h3>
                        <div class="summary-row">
                            <span>Items</span>
                            <span>{{ items|length }}</span>
                        </div>
                        <div class="summary-row">
                            <span>Total</span>
                            <span>TZS {{ "{:,}".format(total) }}</span>
                        </div>
                        <div class="actions" style="margin-top:20px;">
                            <a href="{{ url_for('checkout') }}" class="btn btn-primary">Proceed to Checkout</a>
                        </div>
                    </div>
                </div>
            {% else %}
                <div class="summary">
                    <p>Your cart is empty.</p>
                    <div class="actions" style="margin-top:16px;">
                        <a href="{{ url_for('shop') }}" class="btn btn-primary">Go to Shop</a>
                    </div>
                </div>
            {% endif %}
        </div>
    </section>
    """, items=items, total=total)

    return render_page("Cart", content)

@app.route("/checkout", methods=["GET", "POST"])
def checkout():
    items, total = cart_items_with_details()

    if not items:
        flash("Your cart is empty.")
        return redirect(url_for("shop"))

    if request.method == "POST":
        customer_name = request.form.get("customer_name", "").strip()
        email = request.form.get("email", "").strip()
        phone = request.form.get("phone", "").strip()
        payment_method = request.form.get("payment_method", "").strip()

        if not customer_name or not email or not phone or not payment_method:
            flash("Please fill all checkout fields.")
            return redirect(url_for("checkout"))

        order = {
            "id": str(uuid.uuid4())[:8].upper(),
            "customer_name": customer_name,
            "email": email,
            "phone": phone,
            "payment_method": payment_method,
            "items": items,
            "total": total,
            "status": "Pending"
        }
        orders.append(order)

        session["cart"] = {}
        flash(f"Order {order['id']} placed successfully. Payment status: Pending.")
        return redirect(url_for("success", order_id=order["id"]))

    content = render_template_string("""
    <section class="section">
        <div class="container">
            <h1 class="section-title">Checkout</h1>

            <div class="two-col">
                <form method="POST" class="summary">
                    <h3 style="margin-bottom:16px;">Customer Details</h3>
                    <div style="margin-bottom:14px;">
                        <input type="text" name="customer_name" class="form-control" placeholder="Full Name">
                    </div>
                    <div style="margin-bottom:14px;">
                        <input type="email" name="email" class="form-control" placeholder="Email Address">
                    </div>
                    <div style="margin-bottom:14px;">
                        <input type="text" name="phone" class="form-control" placeholder="Phone Number">
                    </div>
                    <div style="margin-bottom:14px;">
                        <select name="payment_method" class="form-control">
                            <option value="">Select Payment Method</option>
                            <option value="Mobile Money">Mobile Money</option>
                            <option value="Card">Card</option>
                            <option value="QR Code">QR Code</option>
                        </select>
                    </div>
                    <button type="submit" class="btn btn-primary" style="width:100%;">Place Order</button>
                </form>

                <div class="summary">
                    <h3 style="margin-bottom:16px;">Order Summary</h3>
                    {% for item in items %}
                        <div class="summary-row">
                            <span>{{ item.name }} x{{ item.quantity }}</span>
                            <span>TZS {{ "{:,}".format(item.item_total) }}</span>
                        </div>
                    {% endfor %}
                    <hr style="border-color: rgba(255,255,255,0.08); margin: 14px 0;">
                    <div class="summary-row">
                        <strong>Total</strong>
                        <strong>TZS {{ "{:,}".format(total) }}</strong>
                    </div>
                </div>
            </div>
        </div>
    </section>
    """, items=items, total=total)

    return render_page("Checkout", content)

@app.route("/success/<order_id>")
def success(order_id):
    order = next((o for o in orders if o["id"] == order_id), None)
    if not order:
        return render_page("Not Found", "<div class='container section'><h1>Order not found</h1></div>"), 404

    content = render_template_string("""
    <section class="section">
        <div class="container">
            <div class="summary">
                <h1 style="margin-bottom:14px;">Order Successful</h1>
                <p class="muted">Thank you, {{ order.customer_name }}. Your order has been placed.</p>
                <div style="margin-top:20px;">
                    <div class="summary-row"><span>Order ID</span><span>{{ order.id }}</span></div>
                    <div class="summary-row"><span>Email</span><span>{{ order.email }}</span></div>
                    <div class="summary-row"><span>Phone</span><span>{{ order.phone }}</span></div>
                    <div class="summary-row"><span>Payment Method</span><span>{{ order.payment_method }}</span></div>
                    <div class="summary-row"><span>Status</span><span>{{ order.status }}</span></div>
                    <div class="summary-row"><span>Total</span><span>TZS {{ "{:,}".format(order.total) }}</span></div>
                </div>
                <div class="actions" style="margin-top:20px;">
                    <a href="{{ url_for('home') }}" class="btn btn-primary">Back Home</a>
                </div>
            </div>
        </div>
    </section>
    """, order=order)

    return render_page("Success", content)

@app.route("/about")
def about():
    content = """
    <section class="section">
        <div class="container">
            <div class="summary">
                <h1 style="margin-bottom:14px;">About Us</h1>
                <p class="muted">
                    GamingTZ Pro is a modern digital gaming store focused on games, mods, accounts,
                    maps, and top-up services. This starter project is built with Flask and can later
                    be upgraded with database, login system, payment gateway, and admin authentication.
                </p>
            </div>
        </div>
    </section>
    """
    return render_page("About", content)

@app.route("/contact", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        message = request.form.get("message", "").strip()

        if not name or not email or not message:
            flash("Please fill all contact form fields.")
            return redirect(url_for("contact"))

        flash("Message sent successfully.")
        return redirect(url_for("contact"))

    content = """
    <section class="section">
        <div class="container">
            <div class="summary" style="max-width:700px; margin:auto;">
                <h1 style="margin-bottom:18px;">Contact Us</h1>
                <form method="POST">
                    <div style="margin-bottom:14px;">
                        <input type="text" name="name" class="form-control" placeholder="Your Name">
                    </div>
                    <div style="margin-bottom:14px;">
                        <input type="email" name="email" class="form-control" placeholder="Your Email">
                    </div>
                    <div style="margin-bottom:14px;">
                        <textarea name="message" rows="5" class="form-control" placeholder="Your Message"></textarea>
                    </div>
                    <button type="submit" class="btn btn-primary">Send Message</button>
                </form>
            </div>
        </div>
    </section>
    """
    return render_page("Contact", content)

@app.route("/admin", methods=["GET", "POST"])
def admin():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        category = request.form.get("category", "").strip()
        price = request.form.get("price", "").strip()
        image = request.form.get("image", "").strip()
        description = request.form.get("description", "").strip()

        if not name or not category or not price or not image or not description:
            flash("Please fill all product fields.")
            return redirect(url_for("admin"))

        try:
            price = int(price)
        except ValueError:
            flash("Price must be a valid number.")
            return redirect(url_for("admin"))

        new_product = {
            "id": str(len(products) + 1),
            "name": name,
            "category": category,
            "price": price,
            "image": image,
            "description": description
        }
        products.append(new_product)
        flash("Product added successfully.")
        return redirect(url_for("admin"))

    content = render_template_string("""
    <section class="section">
        <div class="container">
            <h1 class="section-title">Admin Panel</h1>

            <div class="two-col">
                <form method="POST" class="summary">
                    <h3 style="margin-bottom:16px;">Add Product</h3>
                    <div style="margin-bottom:14px;">
                        <input type="text" name="name" class="form-control" placeholder="Product Name">
                    </div>
                    <div style="margin-bottom:14px;">
                        <input type="text" name="category" class="form-control" placeholder="Category">
                    </div>
                    <div style="margin-bottom:14px;">
                        <input type="number" name="price" class="form-control" placeholder="Price">
                    </div>
                    <div style="margin-bottom:14px;">
                        <input type="text" name="image" class="form-control" placeholder="Image URL">
                    </div>
                    <div style="margin-bottom:14px;">
                        <textarea name="description" rows="5" class="form-control" placeholder="Description"></textarea>
                    </div>
                    <button type="submit" class="btn btn-primary">Add Product</button>
                </form>

                <div class="summary">
                    <h3 style="margin-bottom:16px;">Quick Stats</h3>
                    <div class="summary-row"><span>Total Products</span><span>{{ products|length }}</span></div>
                    <div class="summary-row"><span>Total Orders</span><span>{{ orders|length }}</span></div>
                    <div class="summary-row"><span>Pending Orders</span><span>{{ pending_orders }}</span></div>
                </div>
            </div>

            <table class="admin-table">
                <thead>
                    <tr>
                        <th>Name</th>
                        <th>Category</th>
                        <th>Price</th>
                    </tr>
                </thead>
                <tbody>
                    {% for product in products %}
                    <tr>
                        <td>{{ product.name }}</td>
                        <td>{{ product.category }}</td>
                        <td>TZS {{ "{:,}".format(product.price) }}</td>
                    </tr>
                    {% endfor %}
                </tbody>
            </table>
        </div>
    </section>
    """, products=products, orders=orders, pending_orders=len([o for o in orders if o["status"] == "Pending"]))

    return render_page("Admin", content)

@app.route("/health")
def health():
    return {"status": "ok"}

# =========================
# ERROR HANDLERS
# =========================
@app.errorhandler(404)
def not_found(error):
    return render_page("404", """
    <section class="section">
        <div class="container">
            <div class="summary">
                <h1>404 - Page Not Found</h1>
            </div>
        </div>
    </section>
    """), 404

@app.errorhandler(500)
def server_error(error):
    return render_page("500", """
    <section class="section">
        <div class="container">
            <div class="summary">
                <h1>500 - Server Error</h1>
            </div>
        </div>
    </section>
    """), 500

if __name__ == "__main__":
    app.run(debug=True)
