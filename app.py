from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/form')
def form():
    return render_template('form.html')

@app.route('/result', methods=['POST'])
def result():
    name = request.form['name']
    age = request.form.get('age', 'N/A')
    gender = request.form['gender'].lower()
    mood = request.form['mood']
    weather = request.form['weather']
    occasion = request.form['occasion'].lower()

    # Outfit, Accessories, Footwear, Hairstyle
    if gender == "male":
        if occasion == "college":
            outfit = "Casual Shirt & Jeans"
            accessories = "Watch ⌚, Simple Hairstyle 💇‍♂️"
            footwear = "Sneakers 👟"
        elif occasion == "party":
            outfit = "Smart Casual Blazer & Shirt"
            accessories = "Watch ⌚, Styled Hairstyle 💇‍♂️"
            footwear = "Loafers 👞"
        elif occasion == "formal":
            outfit = "Formal Suit & Tie"
            accessories = "Cufflinks, Watch ⌚, Slick Hairstyle 💇‍♂️"
            footwear = "Formal Shoes 👞"
        else:  # casual
            outfit = "T-Shirt & Shorts"
            accessories = "Cap 🧢, Casual Hairstyle 💇‍♂️"
            footwear = "Casual Sneakers 👟"
    elif gender == "female":
        if occasion == "college":
            outfit = "Casual Top & Jeans / Skirt"
            accessories = "Stud Earrings, Watch ⌚, Simple Hairstyle 💇‍♀️"
            footwear = "Sneakers 👟"
        elif occasion == "party":
            outfit = "Party Dress / Stylish Top & Skirt"
            accessories = "Necklace, Earrings, Styled Hairstyle 💇‍♀️"
            footwear = "Heels 👠"
        elif occasion == "formal":
            outfit = "Formal Dress / Suit"
            accessories = "Necklace, Bracelet, Sleek Hairstyle 💇‍♀️"
            footwear = "Formal Shoes 👠"
        else:  # casual
            outfit = "T-Shirt & Skirt / Jeans"
            accessories = "Simple Earrings, Casual Hairstyle 💇‍♀️"
            footwear = "Flats 👡"
    else:  # Other / Non-binary
        outfit = "Neutral Outfit"
        accessories = "Watch / Hairstyle"
        footwear = "Sneakers / Flats"

    vibe = f"{mood} + {weather} vibe"
    confidence = "High 🔥"

    return render_template("result.html", name=name, age=age,
                           outfit=outfit, accessories=accessories,
                           footwear=footwear, vibe=vibe,
                           confidence=confidence)

if __name__ == "__main__":
    app.run(debug=True)