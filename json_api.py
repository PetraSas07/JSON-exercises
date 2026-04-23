from fastapi import FastAPI
from fastapi.responses import JSONResponse
import json


app = FastAPI()

with open("example.json", "r") as file:
    grocery_list = json.load(file)

@app.get("/")
def home():
    print("home")

@app.get("/grocery")
def send_grocery_list():
    return grocery_list

@app.post("/add_grocery")
def add_grocery_list(item, amount):
    grocery_listed = []
    with open("example.json", "r+") as example:
        grocery_listed = json.load(example)
    grocery_listed.append({item : amount})
    print(grocery_listed)
    with open("example.json", "w+") as example:
        json.dump(grocery_listed, example)
    return JSONResponse(content=grocery_listed)


