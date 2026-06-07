

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-36c8e15247e549d7b0d86616888c74cc-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3ODA4MDMxNzEsInAiOnsicm9hIjp7Im5zIjpbIjAxOWVhMDIzLWU4MDEtN2I0My04ZjA0LTJmNDI1NGY4MjcxYyJdfSwicnciOnsibnMiOlsiMDE5ZWEwMjMtZTgwMS03YjQzLThmMDQtMmY0MjU0ZjgyNzFjIl19fSwicmlkIjoiOGYyMjU0ODEtODA4MC00NmJjLWIwNjQtZjBmZGZiZDE0OTU4In0.2QiY-MyIdy-quYbiCw-pze7E_M5tat1w81uQJSlLxHiCbnId8MY__HAiiyxs76vk3G9ThqCquyXMPToKMkqRBA",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

