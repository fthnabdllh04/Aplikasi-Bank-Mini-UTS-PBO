from rekening import Rekening


class RekeningTabungan(Rekening):
    """Subclass RekeningTabungan mewarisi class Rekening."""

    # Constructor berparameter memanggil constructor superclass menggunakan super()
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
        # Minimal 3 atribut private pada subclass
        self.__bunga_tahunan = bunga_tahunan
        self.__limit_tarik_harian = limit_tarik_harian
        self.__jenis_tabungan = jenis_tabungan

    # Getter untuk atribut private subclass
    def get_bunga_tahunan(self) -> float:
        return self.__bunga_tahunan

    def get_limit_tarik_harian(self) -> float:
        return self.__limit_tarik_harian

    def get_jenis_tabungan(self) -> str:
        return self.__jenis_tabungan

    # Method tambahan 1: Menghitung estimasi bunga bulanan dan menambahkannya ke saldo
    def hitung_dan_tambah_bunga(self) -> float:
        bunga_bulanan = self.get_saldo() * (self.__bunga_tahunan / 100 / 12)
        self.setor_tunai(bunga_bulanan)
        return bunga_bulanan

    # Method tambahan 2: Override tarik_tunai untuk mengecek batas limit harian
    def tarik_tunai(self, jumlah: float) -> bool:
        if jumlah > self.__limit_tarik_harian:
            print(
                f"Gagal: Nominal melebihi limit tarik harian (Rp{self.__limit_tarik_harian:,.2f})."
            )
            return False
        return super().tarik_tunai(jumlah)

    # Override info_rekening untuk menampilkan detail khusus tabungan
    def info_rekening(self) -> str:
        return (
            f"[TABUNGAN - {self.__jenis_tabungan}] {super().info_rekening()} | "
            f"Bunga: {self.__bunga_tahunan}%/thn | Limit Tarik: Rp{self.__limit_tarik_harian:,.2f}"
        )