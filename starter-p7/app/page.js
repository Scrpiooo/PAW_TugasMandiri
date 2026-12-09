
"use client";

import { useEffect, useState } from "react";
import KartuMatkul from "../components/KartuMatkul";

export default function Beranda() {
  const [matkul, setMatkul] = useState([]);
  const [loading, setLoading] = useState(true);

  const [kode, setKode] = useState("");
  const [nama, setNama] = useState("");
  const [sks, setSks] = useState("");

  const [errors, setErrors] = useState({});
  const [pesan, setPesan] = useState("");

  function ambilData() {
    fetch("http://127.0.0.1:8000/matkul")
      .then((response) => response.json())
      .then((data) => setMatkul(data))
      .catch(() => setPesan("Gagal mengambil data mata kuliah"))
      .finally(() => setLoading(false));
  }

  useEffect(() => {
    ambilData();
  }, []);

  async function tambahMatkul(e) {
    e.preventDefault();

    setErrors({});
    setPesan("");

    try {
      const response = await fetch("http://127.0.0.1:8000/matkul", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          kode,
          nama,
          sks: Number(sks),
        }),
      });

      const data = await response.json();

      if (response.status === 422) {
        const kesalahan = {};

        data.detail.forEach((item) => {
          const kolom = item.loc[item.loc.length - 1];
          kesalahan[kolom] = item.msg;
        });

        setErrors(kesalahan);
        return;
      }

      if (!response.ok) {
        setPesan(
          typeof data.detail === "string"
            ? data.detail
            : "Gagal menambahkan mata kuliah"
        );
        return;
      }

      setKode("");
      setNama("");
      setSks("");
      setPesan("Mata kuliah berhasil ditambahkan!");
      ambilData();
    } catch {
      setPesan("Tidak dapat terhubung ke server");
    }
  }

  return (
    <main>
      <h1>Mata Kuliah</h1>

      <h2>Tambah Mata Kuliah</h2>

      <form onSubmit={tambahMatkul}>
        <div>
          <label>Kode Mata Kuliah</label>
          <br />
          <input
            value={kode}
            onChange={(e) => setKode(e.target.value)}
          />
          {errors.kode && <p>{errors.kode}</p>}
        </div>

        <div>
          <label>Nama Mata Kuliah</label>
          <br />
          <input
            value={nama}
            onChange={(e) => setNama(e.target.value)}
          />
          {errors.nama && <p>{errors.nama}</p>}
        </div>

        <div>
          <label>SKS</label>
          <br />
          <input
            type="number"
            value={sks}
            onChange={(e) => setSks(e.target.value)}
          />
          {errors.sks && <p>{errors.sks}</p>}
        </div>

        <button type="submit">Tambah</button>
      </form>

      {pesan && <p>{pesan}</p>}

      <h2>Daftar Mata Kuliah</h2>

      {loading && <p>Memuat data...</p>}

      {matkul.map((m) => (
        <KartuMatkul
          key={m.kode}
          kode={m.kode}
          nama={m.nama}
          sks={m.sks}
        />
      ))}
    </main>
  );
}
