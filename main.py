from fastapi import FastAPI,HTTPException

app = FastAPI()
products = ["a","Product1", "Product2", "Product3", "Product4", "Product5"]


@app.get("/Products")

def get_products(value:str):
    if value in products:
        return {"message": f"Product {value} is available."}
    else:
        return HTTPException(status_code=404, detail=f"Product {value} not found.")