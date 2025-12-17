from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI
from pydantic import BaseModel
from ai_engine import get_answer
from admin import load_faqs, add_faq, delete_faq

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class Question(BaseModel):
    question: str

class FAQ(BaseModel):
    category: str
    keywords: str
    answer: str

@app.post("/ask")
def ask(q: Question):
    return {"answer": get_answer(q.question)}

@app.get("/admin/faqs")
def list_faqs():
    df = load_faqs()
    return df.to_dict(orient="records")

@app.post("/admin/add")
def create_faq(faq: FAQ):
    add_faq(faq.category, faq.keywords, faq.answer)
    return {"status": "FAQ added successfully"}

@app.delete("/admin/delete/{faq_id}")
def remove_faq(faq_id: int):
    delete_faq(faq_id)
    return {"status": "FAQ deleted successfully"}
    import os
import uvicorn

if __name__ == "__main__":
    uvicorn.run(
        app,
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 8000))
    )

