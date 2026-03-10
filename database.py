

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-82b20fb3e7bd45609d36f3014d9b3aee-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzMxMjYwOTksInAiOnsicm9hIjp7Im5zIjpbIjAxOWNkNjhkLTAxMDEtN2U4Yi05ZjRhLTNhZDRkNzI5NzVhYyJdfSwicnciOnsibnMiOlsiMDE5Y2Q2OGQtMDEwMS03ZThiLTlmNGEtM2FkNGQ3Mjk3NWFjIl19fSwicmlkIjoiMzllZTY1MDctNzllMy00NGM3LWE1OTctZDFhNTNhMDRjNWY2In0.vx39KRs028yeeY5ThnhylSF2ybgBk0jTENdfyP3ZDFHynX-XpuNv3rHOze6imuF8CebK4wQBdG_3-lYWiqMuBg",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

