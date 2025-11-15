class User():
    def __init__(self, username, current_plan, duration_plan, punya_referral = False, is_new = True):
        self.username = username
        self.current_plan = current_plan
        self.duration_plan = int(duration_plan)
        self.punya_referral = punya_referral
        self.is_new = is_new
        self.plans = {
            1: {
                "nama": "Basic Plan",
                "harga": 120_000,
                "fitur": [
                    "Bisa digunakan untuk streaming",
                    "Bisa digunakan untuk mendownload video",
                    "Hanya tersedia resolusi rendah",
                    "Maksimal perangkat yang terkoneksi hanya 1",
                    "Hanya tersedia film pesta ketiga"
                ]
            },
            2: {
                "nama": "Standard Plan",
                "harga": 160_000,
                "fitur": [
                    "Bisa digunakan untuk streaming",
                    "Bisa digunakan untuk mendownload video",
                    "Tersedia resolusi rendah dan tinggi",
                    "Maksimal perangkat yang terkoneksi hanya 2",
                    "Tersedia film pesta ketiga,F1, Sepak bola, dan Bola basket"
                ]
            },
            3: {
                "nama": "Premium Plan",
                "harga": 200_000,
                "fitur": [
                    "Bisa digunakan untuk streaming",
                    "Bisa digunakan untuk mendownload video",
                    "Tersedia resolusi rendah, tinggi dan super tinggi",
                    "Maksimal perangkat yang terkoneksi hanya 4",
                    "Tersedia film pesta ketiga,F1, Sepak bola, Bola basket, dan film original dari PacFlix"
                ]
            }    
        }
        
        self.harga_diskon = {
            "basic plan" : 115_200,
            "standard plan": 113_600, 
            "premium plan": 192_000
        }
        
    def tampilkan_menu_utama(self):
        print("List plan yang tersedia di PacFlix:")
        for key, plan in self.plans.items():
            print(f"{key}.{plan["nama"]}")
        
        while True:
            try:
                pilih = int(input("Pilih list yang ingin anda ketahui: "))
                if pilih in self.plans:
                    return pilih
                else:
                    print("Pilihan tidak valid")
            except ValueError:
                print("Masukan harus berupa angka")
        
    def tampilkan_detail_plan(self, plan_id):
        plan = self.plans[plan_id]
        print(f"\nFitur yang tersedia pada {plan['nama']} adalah:")
        for fitur in plan['fitur']:
            print(f"- {fitur}")
        print(f"Harga berlangganan {plan['nama']} adalah {plan['harga']}")
        print("-" * 20)
        
    def jalankan_menu(self):
        while True:
            validasi = input("Apakah anda ingin melihat menu utama (ya/tidak)?")
            
            if validasi.lower() == "ya": 
                pilihan_user = self.tampilkan_menu_utama()
                self.tampilkan_detail_plan(pilihan_user)
            elif validasi.lower() == "tidak":
                break
            else:
                print("Input tidak valid. Harap masukkan 'ya' atau 'tidak'")          
    def check_plan(self):
        return self.current_plan
    
    def check_duration(self):
        return self.duration_plan
    
    def upgrade_plan(self):
        print(f"Status Anda saat ini: {self.check_plan()}. Durasi: {self.check_duration()} bulan")
        if self.current_plan.lower() == "basic plan":
            print("Basic plan bisa diupgrade ke standard plan atau premium plan")
            while True:
                pilih_upgrade = input("Silahkan pilih upgrade plan yang tersedia (standard plan/premium plan)")    
                try:
                    if pilih_upgrade.lower() == "standard plan":
                        self.current_plan = "standard plan"
                        harga_bayar = self.hitung_harga_final("standard plan")
                        if harga_bayar is not None:
                            self.proses_pembayaran(harga_bayar) # Kirim harga ke proses_pembayaran
                            self.is_new = False
                        break
                    elif pilih_upgrade.lower() == "premium plan":
                        self.current_plan = "premium plan"
                        harga_bayar = self.hitung_harga_final("premium plan")
                        if harga_bayar is not None:
                            self.proses_pembayaran(harga_bayar)
                            self.is_new = False
                        break
                    else:
                        print("Pilihan tidak tersedia")
                except ValueError:
                    print("Masukkan harus berupa string")
        elif self.current_plan.lower() == "standard plan":
            print("Standard plan hanya bisa di upgrade ke premium plan")
            while True:
                upgrade = input("Apakah anda ingin mengupgrade plan ke premium plan? (ya/tidak)?")
                try:
                    if upgrade.lower() == "ya":
                        self.current_plan = "premium plan"
                        harga_bayar = self.hitung_harga_final("premium plan")
                        if harga_bayar is not None:
                            self.proses_pembayaran(harga_bayar)
                            self.is_new = False
                        break
                    elif upgrade.lower() == "tidak":
                        pass
                    else:
                        print("inputan tidak valid")
                except ValueError:
                    print("Masukkan harus berupa string")
        elif self.current_plan.lower() == "premium plan":
            print("Anda sudah menggunakan premium plan, tidak bisa upgrade lagi")
        else:
            print("Tidak ada plan yang sesuai")
            

    def hitung_harga_final(self, target_plan_nama):
        # 1. Dapatkan harga normal dari 'plans'
        harga_normal = 0
        for plan in self.plans.values():
            if plan['nama'].lower() == target_plan_nama.lower():
                harga_normal = plan['harga']
                break

        if harga_normal == 0:
            print("Error: Plan tidak ditemukan")
            return None

        # 2. Terapkan logika diskon (prioritaskan referral untuk pengguna baru)
        if self.is_new and self.punya_referral:
            # Gunakan harga dari 'harga_diskon'
            harga_final = self.harga_diskon.get(target_plan_nama.lower(), harga_normal)
            print(f"Anda pengguna baru dengan referral! Harga spesial: Rp {harga_final}")
            return harga_final

        # 3. Logika diskon durasi (jika tidak dapat diskon referral)
        elif self.duration_plan > 12:
            harga_final = harga_normal * 0.95  # Diskon 5%
            print(f"Anda pelanggan lama! Dapat diskon 5%. Harga: Rp {int(harga_final)}")
            return int(harga_final)

        # 4. Tanpa diskon
        else:
            print(f"Harga normal: Rp {harga_normal}")
            return harga_normal
            
            
    # def logika_diskon(self):
    #     if self.duration_plan > 12:
    #         print(f"Anda mendapatkan diskon khusus sebesar 5%")
    #         if self.current_plan == "standard plan":
    #             harga_diskon =  160_000 - (160_000*0.05)
    #             print(f"Harganya menjadi: {harga_diskon}")
    #         elif self.current_plan == "premium plan":
    #             harga_diskon =  200_000 - (200_000*0.05)
    #             print(f"Harganya menjadi: {harga_diskon}")
    #         else:
    #             pass
    #     else:
    #         print("Harga normal")
    
    # def logika_kode_referral(self):
    #     target_plan = self.current_plan.lower()
    #     diskon = 0
    #     if self.punya_referral:
    #         for plan, harga in self.harga_diskon.items():
    #             if plan == target_plan:
    #                 diskon = harga
    #                 break
    #     print(f"Harga diskon untuk kode referral adalah: Rp {diskon}")
                   
                 
    
    def proses_pembayaran(self, total_harga):
        while True:
            try:
                bayar = int(input("Masukkan nominal: "))
                
                if bayar < total_harga:
                    print(f"Uang anda kurang Rp {total_harga - bayar}. Harap masukkan nominal yang sesuai")
                elif bayar >= total_harga:
                    print("Terima kasih atas pembayarannya")
                    uang_kembalian = bayar - total_harga
                    if uang_kembalian > 0:
                        print(f"Uang kembalian anda Rp {uang_kembalian}")
                    break
            except ValueError:
                print("Masukan harus berupa angka")
                
user1 = User("Cahya", "basic plan", "3")
user1.jalankan_menu()    
user2 = User("Shandy", "standard plan", "5")
print(user2.check_plan())
user3 = User("Ana", "basic plan", "13")
user3.upgrade_plan()
user4 = User("Faizal", "standard plan", "0", True)