
from sqlalchemy import select

from app.database import engine
from app.models import Matkul
from sqlalchemy.orm import Session


with Session(engine) as session:
    statement = (
        select(Matkul)
        .where(Matkul.sks == 3)
        .order_by(Matkul.nama)
    )

    hasil = session.scalars(statement).all()

    for matkul in hasil:
        print(f"{matkul.kode} - {matkul.nama} ({matkul.sks} SKS)")
