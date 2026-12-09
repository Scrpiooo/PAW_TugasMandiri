
from sqlalchemy.orm import Session

from app.database import engine
from app.models import Matkul

with Session(engine) as session:
    matkul_baru = Matkul(
        kode="IF25-21999",
        nama="Pemrograman Python",
        sks=3
    )

    session.add(matkul_baru)
    session.add(matkul_baru)

    print("Mata kuliah berhasil ditambahkan!")
