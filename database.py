from sqlmodel import create_engine,SQLModel,Session
from passlib.context import CryptContext

DATABASE_URL="sqlite:///chatbot.db"

engine=create_engine(DATABASE_URL,echo=True)

def get_session():
    with Session(engine) as session:
        yield session
    

def get_password()->CryptContext:
    return CryptContext(schemes=["bcrypt"],deprecated="auto")

def verify_password(plain_password,hashed_password)->bool:
    return get_password().verify(plain_password,hashed_password)

def get_password_hash(password)->str:
    return get_password().hash(password)