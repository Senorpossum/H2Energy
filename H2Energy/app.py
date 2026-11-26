from flask import Flask, render_template

app = Flask(__name__)

# drink 1
ultra_name = "Ultra Pure"
ultra_quote = "Forged by the Cold. - Jeff Bezos"
ultra_price = "£2.49"

# drink 2
arctic_name = "Arctic Pure"
arctic_quote = "Purity, Perfected. - Elon Musk"
arctic_price = "£2.49"

# drink 3
black_name = "Black Ice"
black_quote = "Banging drink. - John H2"
black_price = "£2.49"

# faq list
faqs = [
    "Q: What makes H2 Energy different? A: It has 0g sugar, filtered water, electrolytes.",
    "Q: Are they limited edition? A: Yes, both 500 mL cans are Limited Edition Batch 001.",
    "Q: Are the cans recyclable? A: Yes, they are made of aluminum."
]

# home page
@app.route("/")
def home():
    return render_template("index.html", u_name=ultra_name, a_name=arctic_name)

# about page
@app.route("/about")
def about():
    return render_template("about.html")

# faq page
@app.route("/faqs")
def show_faqs():
    return render_template("FAQs.html", faqs=faqs)

# ultra pure page
@app.route("/UltraPure")
def UltraPure():
    return render_template("UltraPure.html", name=ultra_name, quote=ultra_quote, price=ultra_price)

# arctic pure page
@app.route("/ArcticPure")
def ArcticPure():
    return render_template("ArcticPure.html", name=arctic_name, quote=arctic_quote, price=arctic_price)

# Black ice page
@app.route("/BlackIce")
def BlackIce():
    return render_template("BlackIce.html", name=black_name, quote=black_quote, price=black_price)

# starts the server
if __name__ == "__main__":
    app.run(debug=True)