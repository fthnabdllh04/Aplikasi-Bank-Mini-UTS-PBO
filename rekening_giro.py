from rekening import Rekening


class RekeningGiro(Rekening):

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

    def cek_daya_tarik_maksimal(self) -> float:
        return self.get_saldo() + self.__limit_overdraft

    def potong_biaya_admin(self) -> bool:
        return self.tarik_tunai(self.__biaya_admin)

    # OVERRIDE 1: penarikan hingga batas overdraft
    def tarik_tunai(self, jumlah: float) -> bool:
        if not self.get_status_aktif():
            print("Gagal: Rekening dalam keadaan tidak aktif/beku.")
            return False
        if jumlah <= 0:
            print("Gagal: Nominal tarik harus lebih dari 0.")
            return False
        if jumlah <= self.cek_daya_tarik_maksimal():
            self._ubah_saldo(-jumlah)
            return True
        print("Gagal: Melebihi saldo + limit overdraft.")
        return False

    # OVERRIDE 2: biaya admin
    def proses_bulanan(self) -> str:
        if self.potong_biaya_admin():
            return f"Biaya admin bulanan sebesar Rp{self.__biaya_admin:,.2f} berhasil dipotong!"
        return "Gagal memotong biaya admin bulanan."

    # OVERRIDE 3: Info rekening untuk giro
    def info_rekening(self) -> str:
        return (
            f"[GIRO - {self.__nama_perusahaan}] {super().info_rekening()} | "
            f"Limit Overdraft: Rp{self.__limit_overdraft:,.2f}"
        )