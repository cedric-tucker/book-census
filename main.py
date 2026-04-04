from fastapi import FastAPI
from dotenv import load_dotenv
import os
import httpx

load_dotenv()
API_KEY = os.getenv("API_KEY")

app = FastAPI()
@app.get("/search")
async def create_item(title: str):
    URL = f"https://www.googleapis.com/books/v1/volumes?q={title}&key={API_KEY}"
    async with httpx.AsyncClient() as client:
        response = await client.get(URL)
        # return response.json()
        return filter_blob(response.json()) 
    

def filter_blob(response):
    books = []
    for item in response.get("items", []):
        info = item.get("volumeInfo", {})
        book = {
            "title": info.get("title"),
            "authors": info.get("authors"),
            "description": info.get("description"),
            "thumbnail": info.get("imageLinks", {}).get("thumbnail"),
            "pageCount": info.get("pageCount"),
        }
        identifiers = info.get("industryIdentifiers", [])
        book["isbn_13"] = next((i["identifier"] for i in identifiers if i["type"] == "ISBN_13"), None)
        book["isbn_10"] = next((i["identifier"] for i in identifiers if i["type"] == "ISBN_10"), None)
        
        books.append(book)
    return books
        