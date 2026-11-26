from datetime import datetime
from rekening import Rekening


class Transaksi:
    """Class Transaksi yang berelasi (Association) dengan tepat satu objek Rekening."""

    # Constructor berparameter menerima objek Rekening sebagai bentuk relasi Association
    def __init__(
        self,
        id_transaksi: str,
        rekening: Rekening,
        jenis_transaksi: str,
        nominal: float,
    ):
        # Minimal 3 atribut private
        self.__id_transaksi = id_transaksi
        self.__rekening = rekening  # Relasi Association ke 1 objek Rekening
        self.__jenis_transaksi = jenis_transaksi  # "SETOR" atau "TARIK"
        self.__nominal = nominal
        self.__waktu = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.__status_berhasil = False

    # Getter untuk menjaga enkapsulasi
    def get_id_transaksi(self) -> str:
        return self.__id_transaksi

    def get_rekening(self) -> Rekening:
        return self.__rekening

    def get_jenis_transaksi(self) -> str:
        return self.__jenis_transaksi

    def get_nominal(self) -> float:
        return self.__nominal

    def get_status_berhasil(self) -> bool:
        return self.__status_berhasil

    # Method tambahan 1: Eksekusi transaksi pada objek rekening terkait
    def proses_transaksi(self) -> bool:
        if self.__jenis_transaksi.upper() == "SETOR":
            self.__status_berhasil = self.__rekening.setor_tunai(self.__nominal)
        elif self.__jenis_transaksi.upper() == "TARIK":
            self.__status_berhasil = self.__rekening.tarik_tunai(self.__nominal)
        else:
            print("Jenis transaksi tidak dikenali.")
            self.__status_berhasil = False
        return self.__status_berhasil

    # Method tambahan 2: Cetak struk/riwayat transaksi
    def detail_transaksi(self) -> str:
        status = "BERHASIL" if self.__status_berhasil else "GAGAL"
        return (
            f"[{self.__waktu}] ID: {self.__id_transaksi} | "
            f"No. Rek: {self.__rekening.get_no_rekening()} ({self.__rekening.get_nama_pemilik()}) | "
            f"Jenis: {self.__jenis_transaksi.upper()} | Nominal: Rp{self.__nominal:,.2f} | Status: {status}"
        )