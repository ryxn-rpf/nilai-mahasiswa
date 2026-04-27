import streamlit as st
import pandas as pd

# ---------------- LOGIN SYSTEM ----------------
def login():
    st.title("Login Sistem Nilai Mahasiswa")

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        if username == "admin" and password == "123":
            st.session_state["login"] = True
        else:
            st.error("Username / Password salah")

# ---------------- HITUNG NILAI ----------------
def hitung_nilai(tugas, uts, uas):
    nilai_akhir = (0.3 * tugas) + (0.3 * uts) + (0.4 * uas)

    # Rule-Based IF-THEN
    if nilai_akhir >= 85:
        grade = "A"
        ket = "Lulus"
    elif nilai_akhir >= 75:
        grade = "B"
        ket = "Lulus"
    elif nilai_akhir >= 65:
        grade = "C"
        ket = "Lulus"
    elif nilai_akhir >= 50:
        grade = "D"
        ket = "Tidak Lulus"
    else:
        grade = "E"
        ket = "Tidak Lulus"

    return nilai_akhir, grade, ket

# ---------------- CRUD DATA ----------------
def crud():
    st.title("Sistem Nilai Mahasiswa")

    # Database sederhana (session)
    if "data" not in st.session_state:
        st.session_state["data"] = pd.DataFrame(
            columns=["Nama", "Tugas", "UTS", "UAS", "Nilai Akhir", "Grade", "Keterangan"]
        )

    st.subheader("Tambah Data")
    nama = st.text_input("Nama Mahasiswa")
    tugas = st.number_input("Nilai Tugas", 0, 100)
    uts = st.number_input("Nilai UTS", 0, 100)
    uas = st.number_input("Nilai UAS", 0, 100)

    if st.button("Simpan"):
        nilai_akhir, grade, ket = hitung_nilai(tugas, uts, uas)

        data_baru = pd.DataFrame([{
            "Nama": nama,
            "Tugas": tugas,
            "UTS": uts,
            "UAS": uas,
            "Nilai Akhir": nilai_akhir,
            "Grade": grade,
            "Keterangan": ket
        }])

        st.session_state["data"] = pd.concat(
            [st.session_state["data"], data_baru],
            ignore_index=True
        )

        st.success("Data berhasil ditambahkan!")

    # ---------------- READ ----------------
    st.subheader("Data Mahasiswa")
    st.dataframe(st.session_state["data"])

    # ---------------- DELETE ----------------
    st.subheader("Hapus Data")

    if len(st.session_state["data"]) > 0:
        index_hapus = st.number_input(
            "Index yang akan dihapus",
            min_value=0,
            max_value=len(st.session_state["data"]) - 1,
            step=1
        )

        if st.button("Hapus"):
            st.session_state["data"] = st.session_state["data"].drop(index_hapus).reset_index(drop=True)
            st.success("Data berhasil dihapus")
    else:
        st.warning("Data masih kosong, tidak ada yang bisa dihapus")

# ---------------- MAIN ----------------
if "login" not in st.session_state:
    st.session_state["login"] = False

if not st.session_state["login"]:
    login()
else:
    crud()