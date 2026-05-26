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
    name = request.form.get('name')
    age = request.form.get('age')
    gender = request.form.get('gender')
    mood = request.form.get('mood')
    weather = request.form.get('weather')
    daytype = request.form.get('daytype')
    occasion = request.form.get('occasion', '').lower()

    # ---------------- AI RULE LOGIC ----------------

    if "wedding" in occasion:
        outfit = "Elegant Traditional Outfit 👗"
        footwear = "Ethnic Heels / Sandals"
        accessories = "Heavy Jewellery Set"
        hairstyle = "Curls or Bun Look"

    elif "party" in occasion:
        outfit = "Stylish Party Wear ✨"
        footwear = "Heels / Sneakers"
        accessories = "Watch + Bracelet"
        hairstyle = "Trendy Hair Style"

    elif "office" in occasion:
        outfit = "Formal Office Wear 👔"
        footwear = "Formal Shoes"
        accessories = "Minimal Watch"
        hairstyle = "Neat Ponytail / Gel Look"

    elif "casual" in occasion:
        outfit = "Comfortable Casual Wear 👕"
        footwear = "Sneakers"
        accessories = "Simple Accessories"
        hairstyle = "Natural Look"

    else:
        outfit = "Custom Styled Outfit 🎨"
        footwear = "Based on Occasion"
        accessories = "Matching Accessories"
        hairstyle = "Styled Look"

    # ---------------- SEND TO HTML ----------------

    return render_template(
        "result.html",
        name=name,
        age=age,
        gender=gender,
        mood=mood,
        weather=weather,
        daytype=daytype,
        outfit=outfit,
        footwear=footwear,
        accessories=accessories,
        hairstyle=hairstyle
    )


@app.route('/thankyou')
def thankyou():
    return render_template('thankyou.html')


# ---------------- RUN APP ----------------

if __name__ == "__main__":
    import webbrowser
    webbrowser.open_new("http://127.0.0.1:5000/")
    app.run(debug=True)