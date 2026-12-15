class Rekening:
    """Superclass yang merepresentasikan rekening bank secara umum."""

    def __init__(self, no_rekening: str, nama_pemilik: str, saldo: float):
        self.__no_rekening = no_rekening
        self.__nama_pemilik = nama_pemilik
        self.__saldo = saldo
        self.__status_aktif = True  

    # Getter
    def get_no_rekening(self) -> str:
        return self.__no_rekening

    def get_nama_pemilik(self) -> str:
        return self.__nama_pemilik

    def get_saldo(self) -> float:
        return self.__saldo

    def get_status_aktif(self) -> bool:
        return self.__status_aktif

    def ubah_nama_pemilik(self, nama_baru: str):
        if nama_baru.strip():
            self.__nama_pemilik = nama_baru

    def set_status_aktif(self, status: bool):
        self.__status_aktif = status

    def _ubah_saldo(self, jumlah: float):
        self.__saldo += jumlah

    def setor_tunai(self, jumlah: float) -> bool:
        if not self.__status_aktif:
            print("Gagal: Rekening dalam keadaan tidak aktif/beku.")
            return False
        if jumlah > 0:
            self.__saldo += jumlah
            return True
        print("Gagal: Nominal setor harus lebih dari 0.")
        return False

    def tarik_tunai(self, jumlah: float) -> bool:
        if not self.__status_aktif:
            print("Gagal: Rekening dalam keadaan tidak aktif/beku.")
            return False
        if 0 < jumlah <= self.__saldo:
            self.__saldo -= jumlah
            return True
        print("Gagal: Saldo tidak mencukupi atau nominal tidak valid.")
        return False

    # Polymorphism 1: Perilaku bulanan
    def proses_bulanan(self) -> str:
        return "Tidak ada proses bulanan khusus untuk rekening umum."

    # Polymorphism 2: Menampilkan info 
    def info_rekening(self) -> str:
        status_str = "Aktif" if self.__status_aktif else "Non-Aktif (Beku)"
        return (
            f"No. Rek: {self.__no_rekening} | Pemilik: {self.__nama_pemilik} | "
            f"Saldo: Rp{self.__saldo:,.2f} | Status: {status_str}"
        )