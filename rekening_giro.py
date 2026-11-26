from rekening import Rekening


class RekeningGiro(Rekening):
    """Subclass RekeningGiro mewarisi class Rekening (mendukung fasilitas overdraft/cerukan)."""

    # Constructor berparameter
    def __init__(
        self,
        no_rekening: str,
        nama_pemilik: str,
        saldo: float,
        limit_overdraft: float,
        nama_perusahaan: str,
        biaya_admin: float = 25000.0,
    ):
        super().__init__(no_rekening, nama_pemilik, saldo)
        # Minimal 3 atribut private pada subclass
        self.__limit_overdraft = limit_overdraft
        self.__nama_perusahaan = nama_perusahaan
        self.__biaya_admin = biaya_admin

    # Getter untuk atribut private subclass
    def get_limit_overdraft(self) -> float:
        return self.__limit_overdraft

    def get_nama_perusahaan(self) -> str:
        return self.__nama_perusahaan

    def get_biaya_admin(self) -> float:
        return self.__biaya_admin

    # Method tambahan 1: Potong biaya administrasi bulanan
    def potong_biaya_admin(self) -> bool:
        return super().tarik_tunai(self.__biaya_admin)

    # Method tambahan 2: Cek total dana tersedia (Saldo + Limit Overdraft)
    def cek_daya_tarik_maksimal(self) -> float:
        return self.get_saldo() + self.__limit_overdraft

    # Override info_rekening untuk menampilkan detail khusus giro
    def info_rekening(self) -> str:
        return (
            f"[GIRO - {self.__nama_perusahaan}] {super().info_rekening()} | "
            f"Limit Overdraft: Rp{self.__limit_overdraft:,.2f}"
        )