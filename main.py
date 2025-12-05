from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
import bcrypt

from . import models, schemas
from .database import Base, engine, get_db

# Cria as tabelas no banco (em produção usar migrações com Alembic)
Base.metadata.create_all(bind=engine)

app = FastAPI(title="MicroSaaS FastAPI + PostgreSQL")

# CORS liberado para testes locais e frontends futuros
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.post("/register", status_code=status.HTTP_201_CREATED)
def register_user(payload: schemas.UserCreate, db: Session = Depends(get_db)):
    existing = db.query(models.User).filter(models.User.username == payload.username).first()
    if existing:
        raise HTTPException(status_code=400, detail="Usuário já existe.")

    hashed = bcrypt.hashpw(payload.password.encode("utf-8"), bcrypt.gensalt())
    user = models.User(username=payload.username, password_hash=hashed.decode("utf-8"))
    db.add(user)
    db.commit()
    db.refresh(user)
    return {"message": "Usuário registrado com sucesso.", "user_id": user.id}


@app.post("/login")
def login(payload: schemas.UserLogin, db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.username == payload.username).first()
    if not user:
        raise HTTPException(status_code=401, detail="Usuário ou senha inválidos.")

    if not bcrypt.checkpw(payload.password.encode("utf-8"), user.password_hash.encode("utf-8")):
        raise HTTPException(status_code=401, detail="Usuário ou senha inválidos.")

    # Nesta versão simples não geramos JWT; retorno é apenas indicativo
    return {"message": "Login OK", "user_id": user.id}


@app.get("/userdata/me", response_model=schemas.UserDataResponse)
def get_my_data(user_id: int, db: Session = Depends(get_db)):
    data = db.query(models.UserData).filter(models.UserData.user_id == user_id).first()
    if not data:
        raise HTTPException(status_code=404, detail="Dados não encontrados para este usuário.")
    return data


@app.post("/userdata/me", response_model=schemas.UserDataResponse)
def set_my_data(user_id: int, payload: schemas.UserDataCreate, db: Session = Depends(get_db)):
    data = db.query(models.UserData).filter(models.UserData.user_id == user_id).first()

    if data is None:
        data = models.UserData(
            user_id=user_id,
            name=payload.name,
            address=payload.address,
            numero=payload.numero,
            complemento=payload.complemento,
            cep=payload.cep,
            hospital=payload.hospital,
        )
        db.add(data)
    else:
        data.name = payload.name
        data.address = payload.address
        data.numero = payload.numero
        data.complemento = payload.complemento
        data.cep = payload.cep
        data.hospital = payload.hospital

    db.commit()
    db.refresh(data)
    return data
