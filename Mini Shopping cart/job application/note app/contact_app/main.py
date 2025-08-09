from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel, EmailStr
from typing import Dict

app = FastAPI()

# In-memory storage (dictionary)
contacts: Dict[str, Dict] = {}

# Contact model
class Contact(BaseModel):
    name: str
    phone: str
    email: EmailStr

# 1️⃣ POST /contacts/ → Create a contact
@app.post("/contacts/")
def create_contact(contact: Contact):
    try:
        if contact.name in contacts:
            raise HTTPException(status_code=400, detail="Contact already exists")
        contacts[contact.name] = contact.dict()
        return {"message": "Contact added successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# 2️⃣ GET /contacts/?name=John → Get a contact (Query parameter)
@app.get("/contacts/")
def get_contact(name: str = Query(..., description="Name of the contact")):
    try:
        if name not in contacts:
            raise HTTPException(status_code=404, detail="Contact not found")
        return contacts[name]
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# 3️⃣ POST /contacts/{name} → Update contact (Path parameter)
@app.post("/contacts/{name}")
def update_contact(name: str, updated_contact: Contact):
    try:
        if name not in contacts:
            raise HTTPException(status_code=404, detail="Contact not found")
        contacts[name] = updated_contact.dict()
        return {"message": "Contact updated successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# 4️⃣ DELETE /contacts/{name} → Delete contact (Path parameter)
@app.delete("/contacts/{name}")
def delete_contact(name: str):
    try:
        if name not in contacts:
            raise HTTPException(status_code=404, detail="Contact not found")
        del contacts[name]
        return {"message": "Contact deleted successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

