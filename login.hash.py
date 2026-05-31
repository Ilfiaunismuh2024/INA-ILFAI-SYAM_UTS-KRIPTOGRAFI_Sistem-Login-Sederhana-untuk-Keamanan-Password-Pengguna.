import hashlib
import json
import os

FILE_USER = "users.json"

# Membaca data user
def load_users():
    if os.path.exists(FILE_USER):
        with open(FILE_USER, "r") as file:
            return json.load(file)
    return {}

# Menyimpan data user
def save_users(users):
    with open(FILE_USER, "w") as file:
        json.dump(users, file, indent=4)

# Hash MD5
def md5_hash(password):
    return hashlib.md5(password.encode()).hexdigest()

# Hash SHA-256
def sha256_hash(password):
    return hashlib.sha256(password.encode()).hexdigest()

# Registrasi User
def register():
    users = load_users()

    username = input("Masukkan Username : ")

    if username in users:
        print("Username sudah digunakan!")
        return

    password = input("Masukkan Password : ")

    print("\nPilih Algoritma Hash")
    print("1. MD5")
    print("2. SHA-256")

    pilihan = input("Pilihan : ")

    if pilihan == "1":
        hasil_hash = md5_hash(password)
        algoritma = "MD5"

    elif pilihan == "2":
        hasil_hash = sha256_hash(password)
        algoritma = "SHA-256"

    else:
        print("Pilihan tidak valid!")
        return

    users[username] = {
        "password": hasil_hash,
        "algoritma": algoritma
    }

    save_users(users)

    print("\n=== DATA TERSIMPAN ===")
    print("Username        :", username)
    print("Password Asli   :", password)
    print("Hasil Hash      :", hasil_hash)
    print("Algoritma Hash  :", algoritma)

# Login User
def login():
    users = load_users()

    username = input("Masukkan Username : ")
    password = input("Masukkan Password : ")

    if username not in users:
        print("User tidak ditemukan!")
        return

    algoritma = users[username]["algoritma"]

    if algoritma == "MD5":
        hash_input = md5_hash(password)
    else:
        hash_input = sha256_hash(password)

    print("\n=== PROSES VERIFIKASI LOGIN ===")
    print("Password Input :", password)
    print("Hash Input     :", hash_input)
    print("Hash Tersimpan :", users[username]["password"])

    if hash_input == users[username]["password"]:
        print("Login Berhasil!")
    else:
        print("Password Salah!")

# Menampilkan Data User
def tampil_user():
    users = load_users()

    print("\n=== DATA USER ===")

    if len(users) == 0:
        print("Belum ada data user.")
        return

    for username, data in users.items():
        print("Username  :", username)
        print("Hash      :", data["password"])
        print("Algoritma :", data["algoritma"])
        print("-" * 40)

# Menu Utama
while True:
    print("\n=== SISTEM LOGIN DENGAN HASHING ===")
    print("1. Registrasi")
    print("2. Login")
    print("3. Lihat Data User")
    print("4. Keluar")

    pilihan = input("Pilih Menu : ")

    if pilihan == "1":
        register()

    elif pilihan == "2":
        login()

    elif pilihan == "3":
        tampil_user()

    elif pilihan == "4":
        print("Program selesai.")
        break

    else:
        print("Pilihan tidak valid!")