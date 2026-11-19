from flask import Flask, render_template

# Create flask application
app = Flask(__name__)

# Editable product data passed into the pages
FLAVOURS = {
    "UltraPure": {
        "name": "Ultra Pure",
        "route": "/UltraPure",
        "image": "images/UltraPure.png",
        "badge": "PURE WATER • LIMITED LAUNCH #01",
        "volume": "500 mL",
        "accent": "#7dd3fc",
        "glow": "rgba(125, 211, 252, 0.35)",
        "quote": "Forged by the Cold.",
        "author": "Jeff Bezos",
        "tagline": "Cryo-filtered glacial water infused with clean natural energy and crisp alpine minerals.",
        "description": (
            "Ultra Pure strips energy hydration back to its cleanest form. Triple-distilled, "
            "sub-zero filtered water meets natural green-coffee caffeine and essential electrolytes "
            "for weightless, zero-sugar refreshment with zero crash."
        ),
        "notes": ["Crisp Glacial Mineral", "Pure Alpine Frost", "Zero-Sugar Clean Finish"],
        "metrics": {
            "Crispness": 98,
            "Chill Factor": 95,
            "Clean Energy": 88,
            "Electrolytes": 92,
        },
        "nutrition": [
            ("Serving Size", "1 Can (500 mL)"),
            ("Energy / Calories", "21 kJ / 5 kcal"),
            ("Total Sugars", "0 g"),
            ("Natural Caffeine", "160 mg"),
            ("Electrolyte Complex", "650 mg"),
            ("Potassium", "220 mg"),
            ("Magnesium", "85 mg"),
            ("Vitamins B6 & B12", "100% RI"),
        ],
        "ingredients": (
            "Triple-Filtered Carbonated Glacial Water, Electrolyte Blend (Potassium Citrate, "
            "Magnesium Lactate, Sea Salt), Natural Green Coffee Bean Caffeine (160 mg), "
            "L-Theanine, Natural Botanical Extracts, Vitamin B6, Vitamin B12."
        ),
    },
    "ArcticPure": {
        "name": "Arctic Pure",
        "route": "/ArcticPure",
        "image": "images/ArcticPure.png",
        "badge": "ARCTIC SERIES • LIMITED LAUNCH #02",
        "volume": "500 mL",
        "accent": "#38bdf8",
        "glow": "rgba(56, 189, 248, 0.45)",
        "quote": "Purity, Perfected.",
        "author": "Elon Musk",
        "tagline": "Sub-zero midnight frost engineered with deep-ocean minerals and amplified focus.",
        "description": (
            "Inspired by high-altitude polar nights, Arctic Pure delivers a sharper, frost-bitten "
            "rush. Infused with cool arctic botanicals, deep-sea trace electrolytes, and 180 mg of "
            "natural caffeine for sustained mental clarity."
        ),
        "notes": ["Sub-Zero Blue Frost", "Cool Arctic Mint", "Deep Mineral Spark"],
        "metrics": {
            "Crispness": 94,
            "Chill Factor": 100,
            "Clean Energy": 95,
            "Electrolytes": 96,
        },
        "nutrition": [
            ("Serving Size", "1 Can (500 mL)"),
            ("Energy / Calories", "42 kJ / 10 kcal"),
            ("Total Sugars", "0 g"),
            ("Natural Caffeine", "180 mg"),
            ("Electrolyte Complex", "780 mg"),
            ("Potassium", "260 mg"),
            ("Magnesium", "110 mg"),
            ("Vitamins B3, B6 & B12", "120% RI"),
        ],
        "ingredients": (
            "Cryo-Purified Sparkling Water, Deep-Ocean Mineral Matrix (Magnesium Chloride, "
            "Potassium Bicarbonate), Natural Caffeine (180 mg), Taurine, Cool Arctic Mint & "
            "Blueberry Essence, Niacin (B3), Vitamin B6, Vitamin B12."
        ),
    },
}

FAQS_LIST = [
    {
        "question": "What makes H2 Energy our new innovative way to hydrate?",
        "answer": (
            "Unlike conventional energy drinks loaded with heavy syrups and 30g+ of sugar, "
            "H2 Energy starts with triple-filtered, cryo-chilled water enriched with bioavailable "
            "electrolytes and clean natural caffeine for rapid hydration and zero sugar crash."
        ),
    },
    {
        "question": "What is the difference between Ultra Pure and Arctic Pure?",
        "answer": (
            "Ultra Pure (160 mg caffeine) delivers a crisp, ultra-clean glacial mineral profile "
            "with a silver frost finish. Arctic Pure (180 mg caffeine) packs an extra electrolyte "
            "boost with a cooler, sub-zero mint and frost botanical edge."
        ),
    },
    {
        "question": "Are Ultra Pure and Arctic Pure Limited Edition cans?",
        "answer": (
            "Yes. Both 500 mL cans are part of Batch 001 of the H2 Energy Limited Edition Launch "
            "Series, featuring condensation-textured metallic finishes."
        ),
    },
    {
        "question": "Do the drinks contain sugar or artificial colours?",
        "answer": (
            "No. Both Ultra Pure and Arctic Pure contain 0 g of sugar, zero artificial dyes, and "
            "are 100% vegan-friendly and gluten-free."
        ),
    },
    {
        "question": "Are the 500 mL cans recyclable?",
        "answer": (
            "Yes, every H2 Energy 500 mL can is made from infinitely recyclable aluminum."
        ),
    },
]


# Homepage route
@app.route("/")
def home():
    return render_template(
        "index.html",
        ultra=FLAVOURS["UltraPure"],
        arctic=FLAVOURS["ArcticPure"],
    )


# About us route
@app.route("/about")
def about():
    return render_template("About.html")


# FAQs route
@app.route("/faqs")
def faqs():
    return render_template("FAQs.html", faqs=FAQS_LIST)


# UltraPure page
@app.route("/UltraPure")
def UltraPure():
    return render_template("UltraPure.html", flavour=FLAVOURS["UltraPure"])


# ArcticPure page
@app.route("/ArcticPure")
def ArcticPure():
    return render_template("ArcticPure.html", flavour=FLAVOURS["ArcticPure"])


# Run the application
if __name__ == "__main__":
    app.run(debug=True)