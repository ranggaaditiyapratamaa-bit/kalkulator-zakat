
import streamlit as st

st.set_page_config(
    page_title="Kalkulator Zakat",
    page_icon="🕌",
    layout="centered"
)

def rupiah(angka):
    return "Rp " + f"{angka:,.0f}".replace(",", ".")

st.title("🕌 KALKULATOR ZAKAT")
st.write("Aplikasi Penghitung Zakat Penghasilan dan Zakat Mal")
st.info("Kadar zakat dalam simulasi ini adalah 2,5%.")

# Pengaturan harga emas
st.sidebar.header("Pengaturan Nisab")

harga_emas = st.sidebar.number_input(
    "Harga emas per gram (Rp)",
    min_value=1,
    value=1500000,
    step=10000
)

nisab = 85 * harga_emas

st.sidebar.write("Nisab tahunan:")
st.sidebar.write(rupiah(nisab))

menu = st.selectbox(
    "Pilih Jenis Zakat",
    ["Zakat Penghasilan", "Zakat Mal"]
)

st.divider()

# ZAKAT PENGHASILAN
if menu == "Zakat Penghasilan":

    st.subheader("💰 Zakat Penghasilan")

    penghasilan = st.number_input(
        "Penghasilan per bulan (Rp)",
        min_value=0,
        value=0,
        step=100000
    )

    nisab_bulanan = nisab / 12

    st.write("Nisab per bulan:", rupiah(nisab_bulanan))

    if st.button("Hitung Zakat Penghasilan"):

        if penghasilan == 0:
            st.warning("Masukkan penghasilan terlebih dahulu.")

        elif penghasilan >= nisab_bulanan:

            zakat = penghasilan * 0.025

            st.success("Penghasilan memenuhi nisab.")

            st.metric(
                "Zakat yang harus dibayar",
                rupiah(zakat)
            )

            st.write(
                "Perhitungan:",
                rupiah(penghasilan),
                "x 2,5% =",
                rupiah(zakat)
            )

        else:
            st.warning("Penghasilan belum mencapai nisab.")

# ZAKAT MAL
elif menu == "Zakat Mal":

    st.subheader("🏦 Zakat Mal")

    uang = st.number_input(
        "Uang tunai dan tabungan (Rp)",
        min_value=0,
        value=0,
        step=100000
    )

    emas = st.number_input(
        "Nilai emas (Rp)",
        min_value=0,
        value=0,
        step=100000
    )

    investasi = st.number_input(
        "Investasi dan harta lainnya (Rp)",
        min_value=0,
        value=0,
        step=100000
    )

    utang = st.number_input(
        "Utang jatuh tempo yang boleh dikurangkan (Rp)",
        min_value=0,
        value=0,
        step=100000
    )

    haul = st.checkbox(
        "Harta telah dimiliki selama satu tahun hijriah"
    )

    total_harta = uang + emas + investasi
    harta_bersih = max(0, total_harta - utang)

    st.write("Nisab zakat mal:", rupiah(nisab))

    if st.button("Hitung Zakat Mal"):

        st.write("Total harta:", rupiah(total_harta))

        st.write(
            "Harta bersih:",
            rupiah(harta_bersih)
        )

        if harta_bersih >= nisab and haul:

            zakat = harta_bersih * 0.025

            st.success("Harta memenuhi nisab dan haul.")

            st.metric(
                "Zakat mal yang harus dibayar",
                rupiah(zakat)
            )

            st.write(
                "Perhitungan:",
                rupiah(harta_bersih),
                "x 2,5% =",
                rupiah(zakat)
            )

        elif harta_bersih < nisab:
            st.warning("Harta belum mencapai nisab.")

        else:
            st.warning("Harta belum memenuhi ketentuan haul.")

st.divider()

st.caption("Dibuat untuk Tugas PTI 12.")
st.caption(
    "Catatan: Aplikasi ini merupakan simulasi sederhana. "
    "Ketentuan zakat dapat berbeda menurut jenis harta "
    "dan panduan lembaga zakat."
)
