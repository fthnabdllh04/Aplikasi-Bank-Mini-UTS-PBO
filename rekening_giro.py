from rekening import Rekening


class RekeningGiro(Rekening):
    """Subclass RekeningGiro mewarisi class Rekening (mendukung fasilitas overdraft/cerukan)."""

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
        self.__limit_overdraft = limit_overdraft
        self.__nama_perusahaan = nama_perusahaan
        self.__biaya_admin = biaya_admin

    # Getter 
    def get_limit_overdraft(self) -> float:
        return self.__limit_overdraft

    def get_nama_perusahaan(self) -> str:
        return self.__nama_perusahaan

    def get_biaya_admin(self) -> float:
        return self.__biaya_admin

    def potong_biaya_admin(self) -> bool:
        return super().tarik_tunai(self.__biaya_admin)

    def cek_daya_tarik_maksimal(self) -> float:
        return self.get_saldo() + self.__limit_overdraft

    def info_rekening(self) -> str:
        return (
            f"[GIRO - {self.__nama_perusahaan}] {super().info_rekening()} | "
            f"Limit Overdraft: Rp{self.__limit_overdraft:,.2f}"
        )