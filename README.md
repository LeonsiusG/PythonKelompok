Tugas 1
# Apa yang terjadi jika kamu mengubah hero1.hp menjadi 500 setelah baris hero1 = Hero...? Coba lakukan print(hero1.hp).
# Output akan berubah menjadi 500


Tugas 2
# Perhatikan parameter lawan pada method serang. Parameter tersebut menerima sebuah objek utuh, bukan hanya string nama. Mengapa ini penting? 
# Karena dengan menerima objek utuh, method serang dapat mengakses dan memodifikasi atribut serta memanggil method dari objek lawan tersebut,
# seperti yang terlihat pada pemanggilan lawan.diserang(self.attack_power).

Tugas 3
# Error yang muncul saat eudora.info() dipanggil
# AttributeError: 'Mage' object has no attribute 'name'

# Mengapa error itu muncul padahal sudah mengirim "Eudora"?
# Karena saat objek Mage dibuat, hanya constructor milik Mage yang dijalankan. Atribut name, hp, dan attack_power sebenarnya dibuat di constructor Hero.
# Tanpa pemanggilan constructor Hero, data tersebut tidak pernah tersimpan di objek, jadi Python menganggap atribut itu tidak ada.

# Peran fungsi super()
# super() digunakan untuk menjalankan constructor class induk dari dalam class anak. Dengan begitu atribut dasar milik Hero otomatis dibuat pada objek Mage 
# sehingga data dari induk dan anak terhubung dan pewarisan berjalan lengkap (method dan atribut).

Tugas 4
# Jika ditambah: print(hero1._Hero__hp)
# Hasil: Nilai HP muncul (tidak error).
# Kenapa bisa diakses? (Name Mangling) Python tidak membuat private absolut. Variabel __hp diubah namanya secara internal menjadi:
# _Hero__hp
# Tujuannya:
# Menghindari tabrakan nama saat inheritance
# Memberi sinyal “ini private, jangan dipakai dari luar”
# Jadi sebenarnya bukan benar-benar dikunci — hanya “disamarkan”.
# Kenapa tetap tidak boleh dilakukan?
# Karena itu melanggar enkapsulasi:
# Melewati validasi setter
# Bisa merusak logika game (misalnya HP negatif, infinite HP, dll)
# Membuat kode sulit dirawat (maintenance buruk)
# Dalam standar OOP, ini dianggap hack / bad practice.

# Uji Validasi (Setter dihapus logikanya)\
# Jika setter hanya:
# self.__hp = nilai_baru
# lalu:
# hero1.set_hp(-100)
# Yang terjadi:
# HP hero menjadi -100
# Kenapa setter penting untuk integritas data game?
# Setter adalah “penjaga aturan dunia game”.
# Tanpa setter:
# Karakter bisa punya HP negatif
# Bisa heal melebihi batas maksimum
# Sistem battle bisa rusak (karakter mati tapi masih hidup)
# Bug exploit mudah terjadi
# Dengan setter:
# Data selalu valid
# Game logic konsisten
# Mencegah cheat dan bug
# Jadi setter bukan cuma pengganti assignment — tapi validator aturan sistem.

Tugas 5
# Error yang muncul:
# TypeError: Can't instantiate abstract class Hero with abstract method serang
# Artinya (bahasa sederhana):
# Hero mewarisi GameUnit yang punya “kontrak” method serang.
# Karena Hero tidak membuat implementasinya, Python menganggap Hero belum lengkap, jadi objeknya tidak boleh dibuat.
# Konsekuensi lupa membuat method interface:
# Class jadi tidak bisa dipakai (tidak bisa di-instansiasi). Program berhenti error → memaksa programmer memenuhi kontrak.

# Mengaktifkan unit = GameUnit()
# Kenapa tidak boleh dibuat objek?
# Karena GameUnit adalah abstract class — hanya cetak biru, belum punya implementasi nyata methodnya.
# Gunanya tetap ada?
# Sebagai template/aturan untuk semua turunan (Hero, Monster).
# Menjamin semua unit pasti punya serang() dan info() sehingga perilakunya konsisten.

Tugas 6
#
#
#
#
#
#
#

