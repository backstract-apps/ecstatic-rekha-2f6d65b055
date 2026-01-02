

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-85d266227f2745b29d70dd53b75c1910-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NjczNzcwMTQsInAiOnsicm9hIjp7Im5zIjpbIjEwY2Q5MzNhLWZhMWYtNDY2YS1hNzJlLTVkMmRjMzNmMzRkNCJdfSwicnciOnsibnMiOlsiMTBjZDkzM2EtZmExZi00NjZhLWE3MmUtNWQyZGMzM2YzNGQ0Il19fSwicmlkIjoiNTkwODM3YTEtMTIzMC00Y2ZmLTljOTAtYTZiYTVmODY3ZmM5In0.RsyntHP2DNptuR4J-PZt0KFIFDtyRKznuIQ3AH0NDKHM5bkRiiboIZ67eHzLhyiguHUewUQOEAr07ZCSOpDVDg",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

