import styles from "./kartu.module.css";

export default function KartuMatkul({ kode, nama, sks }) {
  return (
    <article className={styles.kartu}>
      <h2>{nama}</h2>
      <p>Kode: {kode}</p>
      <p>SKS: {sks}</p>
    </article>
  );
}