from rekening import Rekening


class RekeningTabungan(Rekening):
    """Subclass RekeningTabungan mewarisi class Rekening."""

    def __init__(
        self,
        no_rekening: str,
        nama_pemilik: str,
        saldo: float,
        bunga_tahunan: float,
        limit_tarik_harian: float,
        jenis_tabungan: str = "Reguler",
    ):
        super().__init__(no_rekening, nama_pemilik, saldo)
        self.__bunga_tahunan = bunga_tahunan
        self.__limit_tarik_harian = limit_tarik_harian
        self.__jenis_tabungan = jenis_tabungan

    # Getter
    def get_bunga_tahunan(self) -> float:
        return self.__bunga_tahunan

    def get_limit_tarik_harian(self) -> float:
        return self.__limit_tarik_harian

    def get_jenis_tabungan(self) -> str:
        return self.__jenis_tabungan

    def hitung_dan_tambah_bunga(self) -> float:
        bunga_bulanan = self.get_saldo() * (self.__bunga_tahunan / 100 / 12)
        if self.setor_tunai(bunga_bulanan):
            return bunga_bulanan
        return 0.0

    # OVERRIDE 1:limit harian
    def tarik_tunai(self, jumlah: float) -> bool:
        if jumlah > self.__limit_tarik_harian:
            print(
                f"Gagal: Nominal melebihi limit tarik harian (Rp{self.__limit_tarik_harian:,.2f})."
            )
            return False
        return super().tarik_tunai(jumlah)

    # OVERRIDE 2: mencairkan bunga
    def proses_bulanan(self) -> str:
        bunga = self.hitung_dan_tambah_bunga()
        if bunga > 0:
            return f"Bunga bulanan sebesar Rp{bunga:,.2f} berhasil ditambahkan ke saldo!"
        return "Proses bunga bulanan gagal atau saldo Rp0."

    # OVERRIDE 3: Info rekening untuk tabungan
    def info_rekening(self) -> str:
        return (
            f"[TABUNGAN - {self.__jenis_tabungan}] {super().info_rekening()} | "
            f"Bunga: {self.__bunga_tahunan}%/thn | Limit Tarik: Rp{self.__limit_tarik_harian:,.2f}"
        )