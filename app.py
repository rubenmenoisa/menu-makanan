from flask import Flask, render_template, request, redirect, session

app = Flask(__name__)
app.secret_key = "rahasia"

# ===== DATA =====
users = {}

menu = {
    1: {"nama": "Nasi Goreng", "harga": 15000, "gambar": "nasgor.jpg", "rating": 5, "label": "🔥 Best Seller"},
    2: {"nama": "Mie Ayam", "harga": 12000, "gambar": "miee_ayam.jpg", "rating": 4, "label": "⭐ Favorit"},
    3: {"nama": "Ayam Geprek", "harga": 18000, "gambar": "ayam_geprek.jpg", "rating": 5},
    4: {"nama": "Es Teh", "harga": 5000, "gambar": "es_teh.jpg", "rating": 4.5},
    5: {"nama": "Es Jeruk", "harga": 5000, "gambar": "es_jeruk.jpg", "rating": 4.2},
    6: {"nama": "Mie Goreng", "harga": 12000, "gambar": "miee_goreng.jpg", "rating": 5},
    7: {"nama": "Cappucino", "harga": 8000, "gambar": "capcin.jpg", "rating": 4.3},
    8: {"nama": "Burger Bunut", "harga": 12000, "gambar": "burger.jpg", "rating": 5, "label": "⭐ Favorit"},
    9: {"nama": "mie level", "harga": 15000, "gambar": "level.jpg", "rating": 5, "label": "🆕 Menu Baru"},
    10: {"nama": "es boba coklat", "harga": 10000, "gambar": "boba.jpg", "rating": 5, "label": "🆕 Menu Baru"},
    11: {"nama": "bakso mercon", "harga": 17000, "gambar": "mercon.jpg", "rating": 4},
    12: {"nama": "Sate Ayam", "harga": 20000, "gambar": "sate_ayam.jpg", "rating": 5, "label": "🔥 Best Seller"},
    13: {"nama": "Soto Ayam", "harga": 15000, "gambar": "soto_ayam.jpg", "rating": 4.5},
    14: {"nama": "Nasi Uduk", "harga": 12000, "gambar": "nasi_uduk.jpg", "rating": 4.6},
    15: {"nama": "Nasi Padang", "harga": 25000, "gambar": "nasi_padang.jpg", "rating": 5, "label": "⭐ Favorit"},
    16: {"nama": "Rendang", "harga": 27000, "gambar": "rendang.jpg", "rating": 5},
    17: {"nama": "Ayam Bakar", "harga": 22000, "gambar": "ayam_bakar.jpg", "rating": 4.8},
    18: {"nama": "Ayam Goreng", "harga": 20000, "gambar": "ayam_goreng.jpg", "rating": 4.6},
    19: {"nama": "Tahu Crispy", "harga": 8000, "gambar": "tahu_crispy.jpg", "rating": 4.2},
    20: {"nama": "Tempe Goreng", "harga": 7000, "gambar": "tempe_goreng.jpg", "rating": 4.1},
    21: {"nama": "Kentang Goreng", "harga": 10000, "gambar": "kentang_goreng.jpg", "rating": 4.4},
    22: {"nama": "Seblak", "harga": 14000, "gambar": "seblak.jpg", "rating": 4.7, "label": "⭐ Favorit"},
    23: {"nama": "Bakso Urat", "harga": 16000, "gambar": "bakso_urat.jpg", "rating": 4.5},
    24: {"nama": "Bakso Telur", "harga": 17000, "gambar": "bakso_telur.jpg", "rating": 4.6},
    25: {"nama": "Nasi Kuning", "harga": 13000, "gambar": "nasi_kuning.jpg", "rating": 4.4},
    26: {"nama": "Nasi Pecel", "harga": 12000, "gambar": "nasi_pecel.jpg", "rating": 4.3},
    27: {"nama": "Es Campur", "harga": 10000, "gambar": "es_campur.jpg", "rating": 4.5},
    28: {"nama": "Es Cincau", "harga": 8000, "gambar": "es_cincau.jpg", "rating": 4.2},
    29: {"nama": "Teh Tarik", "harga": 7000, "gambar": "teh_tarik.jpg", "rating": 4.3},
    30: {"nama": "Milkshake Vanilla", "harga": 12000, "gambar": "milkshake_vanilla.jpg", "rating": 4.6, "label": "🆕 Menu Baru"},

}

# ===== UTIL =====
def login_required():
    return "user" in session

def cart_count():
    cart = session.get("cart", {})
    return sum(cart.values())

# ===== GLOBAL TEMPLATE VARIABLE =====
@app.context_processor
def inject_global():
    return {
        "cart_total": cart_count(),
    # \]}'    "user": session.get("user")
    
    }

# ===== HOME =====
@app.route("/")
def home():
    return redirect("/login")

# ===== REGISTER =====
@app.route("/register", methods=["GET", "POST"])
def register():
    pesan = ""
    if request.method == "POST":
        user = request.form["username"]
        pw = request.form["password"]

        if user in users:
            pesan = "Username sudah terdaftar ❌"
        else:
            users[user] = pw
            return redirect("/login")

    return render_template("register.html", pesan=pesan)

# ===== LOGIN =====
@app.route("/login", methods=["GET", "POST"])
def login():
    pesan = ""
    if request.method == "POST":
        user = request.form["username"]
        pw = request.form["password"]

        if users.get(user) == pw:
            session["user"] = user
            session["cart"] = {}
            return redirect("/home")
        else:
            pesan = "Username atau password salah ❌"

    return render_template("login.html", pesan=pesan)

# ===== LOGOUT =====
@app.route("/logout")
def logout():
    session.clear()
    return redirect("/login")

# ===== HOME SETELAH LOGIN =====
@app.route("/home")
def home_page():
    if not login_required():
        return redirect("/login")

    return render_template(
        "home.html",
        user=session["user"],
        cart_total=cart_count()
    )

# ===== MENU =====
@app.route("/menu")
def menu_page():
    if not login_required():
        return redirect("/login")

    return render_template("menu.html", menu=menu)

# ===== TAMBAH KE KERANJANG =====
@app.route("/add/<int:id>")
def add_cart(id):
    if not login_required():
        return redirect("/login")

    cart = session.get("cart", {})
    cart[str(id)] = cart.get(str(id), 0) + 1
    session["cart"] = cart

    return redirect("/menu")

# ===== HAPUS ITEM =====
@app.route("/remove/<int:id>")
def remove_item(id):
    if not login_required():
        return redirect("/login")

    cart = session.get("cart", {})
    cart.pop(str(id), None)
    session["cart"] = cart
    return redirect("/cart")

# ===== KOSONGKAN KERANJANG =====
@app.route("/clear-cart")
def clear_cart():
    if not login_required():
        return redirect("/login")

    session["cart"] = {}
    return redirect("/cart")

# ===== KERANJANG =====
@app.route("/cart")
def cart():
    if not login_required():
        return redirect("/login")

    cart = session.get("cart", {})
    total = sum(menu[int(k)]["harga"] * q for k, q in cart.items())

    return render_template(
        "keranjang.html",
        cart=cart,
        menu=menu,
        total=total
    )

# ===== CHECKOUT =====
@app.route("/checkout")
def checkout():
    if not login_required():
        return redirect("/login")

    cart = session.get("cart", {})
    if not cart:
        return redirect("/menu")

    subtotal = sum(menu[int(k)]["harga"] * q for k, q in cart.items())
    ongkir = 5000
    diskon = int(subtotal * 0.1) if subtotal >= 50000 else 0
    total = subtotal + ongkir - diskon

    with open("transaksi.txt", "a", encoding="utf-8") as f:
        f.write(
            f"{session['user']} | Subtotal: Rp{subtotal} | "
            f"Ongkir: Rp{ongkir} | Diskon: Rp{diskon} | "
            f"Total: Rp{total}\n"
        )

    session["cart"] = {}

    return render_template(
        "checkout.html",
        subtotal=subtotal,
        ongkir=ongkir,
        diskon=diskon,
        total=total
    )

# ===== RIWAYAT =====
@app.route("/riwayat")
def riwayat():
    if not login_required():
        return redirect("/login")

    data = []
    try:
        with open("transaksi.txt", "r", encoding="utf-8") as f:
            for baris in f:
                if baris.startswith(session["user"]):
                    data.append(baris.strip())
    except FileNotFoundError:
        pass

    return render_template("riwayat.html", data=data)

if __name__ == "__main__":
    app.run(debug=True)
