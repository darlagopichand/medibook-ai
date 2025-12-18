from urllib.parse import quote_plus
from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import create_engine, Column, Integer, String, Text
from sqlalchemy.orm import sessionmaker, declarative_base, Session
from pydantic import BaseModel

# --- DATABASE SETUP ---
# CHANGE 'root' and 'password' to your real MySQL username and password!
# Format: mysql+mysqlconnector://username:password@localhost/databasename
from urllib.parse import quote_plus

# 1. Put your password here (even if it has @ or special chars)
password = "Gopi@7575"

# 2. This magically fixes the special characters
encoded_password = quote_plus(password)

# 3. The URL is now safe
DATABASE_URL = f"mysql+mysqlconnector://root:{encoded_password}@localhost/medibook_db"

engine = create_engine(DATABASE_URL)

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# Define the Appointment Table
class Appointment(Base):
    __tablename__ = "appointments"
    id = Column(Integer, primary_key=True, index=True)
    patient_name = Column(String(50))
    symptoms = Column(Text)

# Create the tables in MySQL automatically
Base.metadata.create_all(bind=engine)

# --- API SETUP ---
app = FastAPI()

# Fix CORS so React can talk to this
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # allow_origins=["*"] allows EVERYONE to connect
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- ROUTES ---
class AppointmentCreate(BaseModel):
    patient_name: str
    symptoms: str

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/")
def read_root():
    return {"message": "MediBook Backend is Running! 🐍"}

@app.post("/book/")
def book_appointment(appt: AppointmentCreate, db: Session = Depends(get_db)):
    new_appt = Appointment(patient_name=appt.patient_name, symptoms=appt.symptoms)
    db.add(new_appt)
    db.commit()
    return {"message": "Appointment Booked Successfully"}