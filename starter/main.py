from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

class MatkulIn(BaseModel):
    kode: str = Field(pattern=r"^IF\d{2}-\d{5}$")
    nama: str = Field(min_length=3)
    sks: int = Field(ge=1, le=6)


class MatkulOut(MatkulIn):
    id: int

app = FastAPI(title="API KRS")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

DATA: list[dict] = [
    {"kode": "IF25-22014", "nama": "Pengembangan Aplikasi Web", "sks": 3},
    {"kode": "IF25-22017", "nama": "Pengembangan Aplikasi Mobile", "sks": 3},
    {"kode": "IF25-21012", "nama": "Basis Data", "sks": 3},
    {"kode": "IF25-21099", "nama": "Kerja Praktik", "sks": 2},
]

@app.get("/")
def beranda():
    return {"pesan": "API KRS berjalan"}

@app.get("/matkul")
def daftar_matkul(sks: int | None = None, batas: int = 5):
    hasil = DATA

    if sks is not None:
        hasil = [matkul for matkul in hasil if matkul["sks"] == sks]

    return hasil[:batas]

@app.get("/matkul/{kode}")
def detail_matkul(kode: str):
    for matkul in DATA:
        if matkul["kode"] == kode:
            return matkul

    raise HTTPException(status_code=404, detail="Mata kuliah tidak ditemukan")

@app.get("/halo/{nama}")
def halo(nama: str):
    return {"pesan": f"Halo, {nama}!"}

@app.post("/matkul", response_model=MatkulOut, status_code=201)
def tambah_matkul(m: MatkulIn):
    for matkul in DATA:
        if matkul["kode"] == m.kode:
            raise HTTPException(
                status_code=409,
                detail="Kode mata kuliah sudah terdaftar"
            )

    baru = {"id": len(DATA) + 1, **m.model_dump()}
    DATA.append(baru)

    return baru

@app.put("/matkul/{kode}", response_model=MatkulOut)
def ubah_matkul(kode: str, m: MatkulIn):
    for i, matkul in enumerate(DATA):
        if matkul["kode"] == kode:
            DATA[i] = {"id": matkul.get("id", i + 1), **m.model_dump()}
            return DATA[i]

    raise HTTPException(
        status_code=404,
        detail="Mata kuliah tidak ditemukan"
    )

@app.delete("/matkul/{kode}", status_code=204)
def hapus_matkul(kode: str):
    for i, matkul in enumerate(DATA):
        if matkul["kode"] == kode:
            DATA.pop(i)
            return

    raise HTTPException(
        status_code=404,
        detail="Mata kuliah tidak ditemukan"
    )

# TODO 3: model MatkulIn dan POST /matkul (201, 409 bila kode sudah ada)
# TODO 4: PUT /matkul/{kode} dan DELETE /matkul/{kode} (204)
# TODO tingkat 3: CORSMiddleware untuk http://localhost:3000
