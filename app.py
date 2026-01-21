from fastapi import FastAPI

app = FastAPI()

# Endpoint 1: Home
@app.get("/")
def home():
    return {"message": "Welcome to the Home Page!"}

# Endpoint 2: Hello with path parameter
@app.get("/hello/{name}")
def hello(name: str):
    return {"message": f"Hello, {name}!"}

# Endpoint 3: Square a number using query parameter
@app.get("/square")
def square(number: int):
    return {"number": number, "square": number ** 2}

# Endpoint 4: Greet with optional query parameter
@app.get("/greet")
def greet(name: str = "Guest"):
    return {"message": f"Greetings, {name}!"}

# Endpoint 5: Status check
@app.get("/status")
def status():
    return {"status": "OK", "service": "All systems running"}

# Endpoint 6: Add two numbers (GET using query parameters)
@app.get("/add")
def add(a: int, b: int):
    return {"a": a, "b": b, "sum": a + b}
