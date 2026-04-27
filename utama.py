from flask import Flask, render_template, redirect, session, request
import urllib.parse

app = Flask(__name__)
app.secret_key = "secretkey123"

products = [
    {
        "id": 1,
        "name": "Black Oversized Tee",
        "price": 150000,
        "image": "https://images.unsplash.com/photo-1520975916090-3105956dac38?auto=format&fit=crop&w=400&q=80",
        "desc": "A refined oversized silhouette crafted from premium cotton, offering a perfect balance between comfort and elevated streetwear aesthetics. Designed for effortless layering and everyday sophistication."
    },
    {
        "id": 2,
        "name": "Minimal Jacket",
        "price": 350000,
        "image": "https://images.unsplash.com/photo-1543076447-215ad9ba6923?auto=format&fit=crop&w=400&q=80",
        "desc": "A structured yet versatile outerwear piece, tailored with clean lines and a modern cut. Built to complement both casual and formal looks while maintaining a timeless minimalist identity."
    },
    {
        "id": 3,
        "name": "Slim Fit Pants",
        "price": 250000,
        "image": "https://images.unsplash.com/photo-1516826957135-700dedea698c?auto=format&fit=crop&w=400&q=80",
        "desc": "Expertly tailored slim-fit trousers that enhance a sharp, confident silhouette. Crafted for mobility, comfort, and a polished appearance in every setting."
    }
]

@app.route('/')
def home():
    cart = session.get('cart', {})
    return render_template('index.html', products=products, cart=cart)

@app.route('/product/<int:id>')
def product_detail(id):
    product = next((p for p in products if p["id"] == id), None)
    cart = session.get('cart', {})
    return render_template('detail.html', product=product, cart=cart)

@app.route('/add/<int:id>')
def add(id):
    cart = session.get('cart', {})
    cart[str(id)] = cart.get(str(id), 0) + 1
    session['cart'] = cart
    return redirect(request.referrer or '/')

@app.route('/remove/<int:id>')
def remove(id):
    cart = session.get('cart', {})
    if str(id) in cart:
        cart[str(id)] -= 1
        if cart[str(id)] <= 0:
            del cart[str(id)]
    session['cart'] = cart
    return redirect(request.referrer or '/')

@app.route('/cart')
def cart_page():
    cart = session.get('cart', {})
    cart_items = []
    total = 0

    for id_str, qty in cart.items():
        product = next((p for p in products if str(p["id"]) == id_str), None)
        if product:
            subtotal = product["price"] * qty
            total += subtotal
            cart_items.append({
                "product": product,
                "qty": qty,
                "subtotal": subtotal
            })

    return render_template('cart.html', cart_items=cart_items, total=total)

@app.route('/checkout')
def checkout():
    cart = session.get('cart', {})
    message = "Hello, I would like to order:\n"

    total = 0
    for id_str, qty in cart.items():
        product = next((p for p in products if str(p["id"]) == id_str), None)
        if product:
            subtotal = product["price"] * qty
            total += subtotal
            message += f"- {product['name']} x{qty} = Rp{subtotal}\n"

    message += f"\nTotal: Rp{total}"
    encoded = urllib.parse.quote(message)

    wa_link = f"https://wa.me/6285282528872?text={encoded}"  # ganti nomor kamu
    return redirect(wa_link)

if __name__ == '__main__':
    app.run(debug=True)