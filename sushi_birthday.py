import time
import sys

# Fungsi untuk teks muncul perlahan-lahan
def type_text(teks, delay=0.15):
    for huruf in teks:
        sys.stdout.write(huruf)
        sys.stdout.flush()
        time.sleep(delay)
    print() # baris baru selepas teks habis

# Mula program
type_text("Selamat datang, Sushi!", 0.15)
time.sleep(0.5)


type_text("Birthday Sushi dah dekat,YAYYYYYYY! Jom pilih hadiah yang paling you suka🎁", 0.15)
time.sleep(0.5)

# Pilihan hadiah
type_text("Pilihan 1. Buku", 0.1)
type_text("Pilihan 2. Coklat", 0.1)
type_text("Pilihan 3. Barang", 0.1)
time.sleep(0.3)

# Prompt perlahan-lahan sebelum input
type_text("Sila taip nombor 1 atau 2 atau 3 berdasarkan pilihan Sushi:", 0.15)
pilihan = input("1/2/3: ")

# Tindak balas ikut pilihan
if pilihan == "1":
    tajuk = input("Sushi telah memilih Buku. Sila nyatakan tajuk buku: ")
    type_text(f"Tenkiuuu! Buku yang anda pilih ialah '{tajuk}'.", 0.15)
elif pilihan == "2":
    jenis_coklat = input("Sushi telah memilih Coklat. Sila nyatakan flavour coklat yang Sushi suka: ")
    type_text(f"Tenkiuuu! Coklat yang Sushi pilih ialah '{jenis_coklat}'.", 0.15)
elif pilihan == "3":
    makanan = input("Sushi memilih Barang. Sila nyatakan jika Sushi mahu \033[1mBotol air\033[0m atau \033[1mPensil box\033[0m atau \033[1msila taip pilihan you sendiri\033[0m : ")
    type_text(f"Tenkiuuuu! Barang yang Sushi pilih ialah '{makanan}'.", 0.15)
else:
    type_text("Pilihan tidak sah. Sila jalankan program semula dan pilih 1, 2 , 3, 0.5")
    
     
type_text("Happy Early Birthday, Sushi!! Terima kasih kerana spend masa untuk menjawab soalan ini",0.15)
type_text("Tamat <3",0.5)
