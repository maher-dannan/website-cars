from flask import Flask, render_template
import requests

url = "https://dummyjson.com/products/category/vehicle"
cars_res = requests.get(url)
data_cars = cars_res.json()
app = Flask(__name__)


@app.route("/")
def home():
      return   render_template("home.html",cars=data_cars['products'])


@app.route("/info")
def about():
     return render_template("about.html")

@app.route("/cars")
def cars():
     return ""
    # return render_template("cars.html",cars=data_cars['products'])

@app.route("/cars/<int:id>")
def cars_details(id):
     for car in data_cars['products']:
          if car["id"] == id:
            return render_template("cars.html",cars=car)

@app.route("/contact")
def contact():
     return render_template("contact.html")


# Baue deine eigenen Routen oberhalb dieses Blocks.
if __name__ == "__main__":
    app.run(debug=True)
