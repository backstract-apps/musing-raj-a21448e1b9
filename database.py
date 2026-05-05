

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-622508a82f034997a66918051ce0c989-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3Nzc5NDM5MjksInAiOnsicm9hIjp7Im5zIjpbIjAxOWRmNWI3LTQ0MDEtNzc3OS04NjYxLTc2MTcwYzRjNjFiNSJdfSwicnciOnsibnMiOlsiMDE5ZGY1YjctNDQwMS03Nzc5LTg2NjEtNzYxNzBjNGM2MWI1Il19fSwicmlkIjoiOWY3ZDgwMWYtZTU0OS00MjU1LTg4YTAtYWVlNzdhZmM4MmY3In0.fZAR0jkBHo9g22JjOQKeU-XdB65Kwqly-cFWnDRbqumU-EcpiI5ScST833rzRrxcPu8ylv719roaCFHJN_LpAQ",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

