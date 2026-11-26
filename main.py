from rekening_giro import RekeningGiro
from rekening_tabungan import RekeningTabungan
from transaksi import Transaksi

# List untuk menyimpan objek Rekening dan riwayat Transaksi di memori
daftar_rekening = []
daftar_transaksi = []


def cari_rekening_by_nomor(no_rek: str):
    """Fungsi helper untuk mencari objek rekening berdasarkan nomor rekening."""
    for rek in daftar_rekening:
        if rek.get_no_rekening() == no_rek:
            return rek
    return None


def menu_tambah_data():
    """Menu 1: Tambah Rekening Baru atau Tambah Transaksi."""
    print("\n--- TAMBAH DATA ---")
    print("1. Buka Rekening Tabungan")
    print("2. Buka Rekening Giro")
    print("3. Buat Transaksi (Setor / Tarik)")
    pilih = input("Pilih sub-menu (1-3): ")

    if pilih == "1":
        no_rek = input("Masukkan No. Rekening: ")
        if cari_rekening_by_nomor(no_rek):
            print("Nomor rekening sudah terdaftar!")
            return
        nama = input("Masukkan Nama Pemilik: ")
        saldo = float(input("Masukkan Saldo Awal (Rp): "))
        bunga = float(input("Masukkan Bunga Tahunan (%): "))
        limit = float(input("Masukkan Limit Tarik Harian (Rp): "))
        jenis = input("Jenis Tabungan (Reguler/Prioritas): ")

        # Instansiasi objek RekeningTabungan
        rek_baru = RekeningTabungan(no_rek, nama, saldo, bunga, limit, jenis)
        daftar_rekening.append(rek_baru)
        print("Rekening Tabungan berhasil dibuat!")

    elif pilih == "2":
        no_rek = input("Masukkan No. Rekening: ")
        if cari_rekening_by_nomor(no_rek):
            print("Nomor rekening sudah terdaftar!")
            return
        nama = input("Masukkan Nama Pemilik: ")
        saldo = float(input("Masukkan Saldo Awal (Rp): "))
        overdraft = float(input("Masukkan Limit Overdraft (Rp): "))
        perusahaan = input("Masukkan Nama Perusahaan/Usaha: ")

        # Instansiasi objek RekeningGiro
        rek_baru = RekeningGiro(no_rek, nama, saldo, overdraft, perusahaan)
        daftar_rekening.append(rek_baru)
        print("Rekening Giro berhasil dibuat!")

    elif pilih == "3":
        no_rek = input("Masukkan No. Rekening Tujuan: ")
        rek = cari_rekening_by_nomor(no_rek)
        if not rek:
            print("Rekening tidak ditemukan!")
            return

        id_trx = f"TRX-{len(daftar_transaksi) + 1:03d}"
        jenis = input("Jenis Transaksi (SETOR / TARIK): ").upper()
        nominal = float(input("Masukkan Nominal (Rp): "))

        # Instansiasi objek Transaksi yang berelasi dengan 1 objek Rekening
        trx = Transaksi(id_trx, rek, jenis, nominal)
        if trx.proses_transaksi():
            print(f"Transaksi {id_trx} BERHASIL diproses!")
        else:
            print(f"Transaksi {id_trx} GAGAL diproses!")
        daftar_transaksi.append(trx)
    else:
        print("Pilihan tidak valid.")


def menu_tampilkan_data():
    """Menu 2: Menampilkan seluruh daftar rekening dan riwayat transaksi."""
    print("\n--- DAFTAR REKENING BANK MINI ---")
    if not daftar_rekening:
        print("Belum ada data rekening.")
    else:
        for i, rek in enumerate(daftar_rekening, start=1):
            print(f"{i}. {rek.info_rekening()}")

    print("\n--- RIWAYAT TRANSAKSI ---")
    if not daftar_transaksi:
        print("Belum ada riwayat transaksi.")
    else:
        for trx in daftar_transaksi:
            print(trx.detail_transaksi())


def menu_cari_data():
    """Menu 3: Mencari data rekening berdasarkan No. Rekening."""
    print("\n--- CARI DATA REKENING ---")
    no_rek = input("Masukkan No. Rekening yang dicari: ")
    rek = cari_rekening_by_nomor(no_rek)
    if rek:
        print("Data ditemukan:")
        print(rek.info_rekening())
    else:
        print("Rekening dengan nomor tersebut tidak ditemukan.")


def menu_ubah_data():
    """Menu 4: Mengubah data nama pemilik atau menghitung bunga bulanan."""
    print("\n--- UBAH DATA REKENING ---")
    no_rek = input("Masukkan No. Rekening yang akan diubah: ")
    rek = cari_rekening_by_nomor(no_rek)
    if not rek:
        print("Rekening tidak ditemukan.")
        return

    print(f"Data saat ini: {rek.info_rekening()}")
    print("1. Ubah Nama Pemilik")
    if isinstance(rek, RekeningTabungan):
        print("2. Cairkan Bunga Bulanan ke Saldo")
    elif isinstance(rek, RekeningGiro):
        print("2. Potong Biaya Administrasi Bulanan")

    opsi = input("Pilih aksi: ")
    if opsi == "1":
        nama_baru = input("Masukkan Nama Pemilik Baru: ")
        rek.ubah_nama_pemilik(nama_baru)
        print("Nama pemilik berhasil diperbarui!")
    elif opsi == "2" and isinstance(rek, RekeningTabungan):
        bunga = rek.hitung_dan_tambah_bunga()
        print(f"Bunga sebesar Rp{bunga:,.2f} berhasil ditambahkan ke saldo!")
    elif opsi == "2" and isinstance(rek, RekeningGiro):
        if rek.potong_biaya_admin():
            print("Biaya admin bulanan berhasil dipotong!")
    else:
        print("Pilihan tidak valid.")


def menu_cek_status():
    """Menu 5: Mengecek dan mengubah status aktif/beku rekening."""
    print("\n--- CEK & UBAH STATUS REKENING ---")
    no_rek = input("Masukkan No. Rekening: ")
    rek = cari_rekening_by_nomor(no_rek)
    if not rek:
        print("Rekening tidak ditemukan.")
        return

    status_sekarang = "AKTIF" if rek.get_status_aktif() else "NON-AKTIF (BEKU)"
    print(
        f"Status rekening {rek.get_no_rekening()} ({rek.get_nama_pemilik()}): {status_sekarang}"
    )

    ubah = input("Ubah status rekening? (y/n): ").lower()
    if ubah == "y":
        rek.set_status_aktif(not rek.get_status_aktif())
        status_baru = "AKTIF" if rek.get_status_aktif() else "NON-AKTIF (BEKU)"
        print(f"Status rekening berhasil diubah menjadi: {status_baru}")


def main():
    """Fungsi utama untuk menjalankan perulangan menu CLI."""
    # Data awal (dummy) agar program langsung bisa diuji saat dijalankan
    r1 = RekeningTabungan(
        "1001", "Futhin Abdullah", 1500000.0, 3.5, 5000000.0, "Prioritas"
    )
    r2 = RekeningGiro("2001", "CV Maju Jaya", 10000000.0, 2000000.0, "CV Maju Jaya")
    daftar_rekening.extend([r1, r2])

    while True:
        print("\n==========================================")
        print("     APLIKASI REKENING BANK MINI (CLI)    ")
        print("==========================================")
        print("1. Tambah Data (Rekening / Transaksi)")
        print("2. Tampilkan Data (Rekening & Transaksi)")
        print("3. Cari Data Rekening")
        print("4. Ubah Data Rekening")
        print("5. Cek Status Data Rekening")
        print("6. Keluar dari Program")
        print("==========================================")

        pilihan = input("Masukkan pilihan menu (1-6): ")

        if pilihan == "1":
            menu_tambah_data()
        elif pilihan == "2":
            menu_tampilkan_data()
        elif pilihan == "3":
            menu_cari_data()
        elif pilihan == "4":
            menu_ubah_data()
        elif pilihan == "5":
            menu_cek_status()
        elif pilihan == "6":
            print("Terima kasih telah menggunakan Aplikasi Rekening Bank Mini.")
            break
        else:
            print("Pilihan tidak valid, silakan masukkan angka 1-6.")


if __name__ == "__main__":
    main()