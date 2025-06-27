produk = {"Laptop": 5500000,
          "Smartphone" : 3000000,
          "Tablet": 2000000,
          "Smartwatch": 1500000,
          "Handphone": 500000
}

# cek validasi umur
def cek_umur(umur, harga):
      if umur < 17 and harga > 3000000:
        print("Maaf, Anda belum cukup umur untuk membeli produk ini.")
        return True

# apakah menawar? ya minta input harga per unit harus lebih rendah dari harga asli
def cek_penawaran(tawar, harga):
  persen = 0.80
  penawaran = harga * persen 
  if tawar < penawaran:
    harga = tawar
  else:
     print("Penawaran ditolak. Harga asli digunakan.")
     
def main():
# input nama
  nama = input("Masukkan nama anda: ")
  
# input umur
  umur = int(input("Masukkan umur anda: "))

# input pelanggan member?
  # member = input("Apakah anda pernah berlangganan atau member?: ")
  # if member == "ya":
    
# input gadget yang dibeli?
  print("1. Laptop")
  print("2. Smartphone")
  print("3. Tablet")
  print("4. Smartwatch")
  print("5. Handphone")
  while True:
    gadget = input("Apa yang anda beli?: ")
    if gadget == "1":
      harga = produk.get("Laptop")
      if cek_umur(umur, harga) == True:
        continue
      else:
        print(f"Anda sudah memilih Laptop dengan harga {produk["Laptop"]}")
        break
    elif gadget == "2":
      harga = produk.get("Smartphone")
      if cek_umur(umur, harga) == True:
        continue
      else:
        print(f"Anda sudah memilih Smartphone dengan harga {produk["Smartphone"]}")
        break
    elif gadget == "3":
      harga = produk.get("Tablet")
      if cek_umur(umur, harga) == True:
        continue
      else:
        print(f"Anda sudah memilih Tablet dengan harga {produk["Tablet"]}")
        break
    elif gadget == "4":
      harga = produk.get("Smartwatch")
      if cek_umur(umur, harga) == True:
        continue
      else:
        print(f"Anda sudah memilih Smartwatch dengan harga {produk["Smartwatch"]}")
        break
    elif gadget == "5":
      harga = produk.get("Handphone")
      if cek_umur(umur, harga) == True:
        continue
      else:
        print(f"Anda sudah memilih Handphone dengan harga {produk["Handphone"]}")
        break
    else:
      print("Maaf pilihan anda tidak ada mohon pilih kembali")

# jumlah unitnya
  jumlah = input("Berapa unit yang ingin anda beli?")
  harga_produk = harga * jumlah

  print("==== STRUK PEMBELIAN ====")
  print(f"Nama Pembeli: {nama}")
  print(f"Produk Dibeli: {nama}")
  print(f"Jumlah Unit: {jumlah}")
  print(f"Harga/Unit: {harga_produk}")

main()