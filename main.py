from fastapi import FastAPI, HTTPException

app = FastAPI(
    title="Simple Calculator API",
    description="Docker sikhne ke liye banaya gaya ek simple calculator project",
    version="1.0.0"
)

# 1. Home route (Check karne ke liye ki app chal rahi hai ya nahi)
@app.get("/")
def home():
    return {
        "status": "online",
        "message": "Welcome to Docker Calculator API!",
        "endpoints": {
            "add": "/add?a=10&b=5",
            "subtract": "/subtract?a=10&b=5",
            "multiply": "/multiply?a=10&b=5",
            "divide": "/divide?a=10&b=5",
            "docs": "/docs (Interactive UI for testing)"
        }
    }

# 2. Add operation (Jodna)
@app.get("/add")
def add(a: float, b: float):
    return {"operation": "addition", "a": a, "b": b, "result": a + b}

# 3. Subtract operation (Ghatana)
@app.get("/subtract")
def subtract(a: float, b: float):
    return {"operation": "subtraction", "a": a, "b": b, "result": a - b}

# 4. Multiply operation (Guna karna)
@app.get("/multiply")
def multiply(a: float, b: float):
    return {"operation": "multiplication", "a": a, "b": b, "result": a * b}

# 5. Divide operation (Bhaag karna)
@app.get("/divide")
def divide(a: float, b: float):
    if b == 0:
        raise HTTPException(status_code=400, detail="Cannot divide by zero (0 se divide nahi kar sakte)")
    return {"operation": "division", "a": a, "b": b, "result": a / b}
