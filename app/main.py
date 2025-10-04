from fastapi import FastAPI,Response

app = FastAPI()

@app.get("/health")
async def health_check():
    return {"status":"ok"}

@app.get("/hello")
async def hello():
    return {"ret":"NO"}

"""
def main():
    print("Hello from fastapi-demo-project!")


if __name__ == "__main__":
    main()
"""
