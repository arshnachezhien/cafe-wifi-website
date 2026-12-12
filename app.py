from flask import Flask, render_template, request,redirect, url_for
import csv
app = Flask(__name__)

def load_cafes():
    with open("cafes.csv", "r", newline="") as file:
        reader = csv.DictReader(file)
        cafe_list = []

        for row in reader:
            row["coffee_price"] = int(row["coffee_price"])
            cafe_list.append(row)

    return cafe_list


cafes = load_cafes()


@app.route("/")
def home():
    search_query = request.args.get("search", "").lower()

    filtered_cafes = [
        cafe for cafe in cafes
        if search_query in cafe["name"].lower()
        or search_query in cafe["location"].lower()
    ]

    return render_template("index.html", cafes=filtered_cafes)
@app.route("/add", methods=["GET", "POST"])
def add_cafe():
    if request.method == "POST":
        new_cafe = {
            "name": request.form["name"],
            "location": request.form["location"],
            "coffee_price": max(1, int(request.form["coffee_price"])),
            "wifi": request.form["wifi"],
            "image": request.form["image"]
        }

        cafes.append(new_cafe)

        with open("cafes.csv", "a", newline="") as file:
            writer = csv.DictWriter(
                file,
                fieldnames=["name", "location", "coffee_price", "wifi", "image"]
            )
            writer.writerow(new_cafe)

        return redirect(url_for("home"))

    return render_template("add_cafe.html")
if __name__ == "__main__":
    app.run(debug=True)