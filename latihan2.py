class Hero:
    def __init__(self, name, hp, attack_power):
        self.name = name
        self.hp = hp
        self.attack_power = attack_power

    # Method menyerang: Objek ini (self) menyerang objek lain (lawan)
    def serang(self, lawan):
        print(f"{self.name} menyerang {lawan.name}!")
        lawan.diserang(self.attack_power)

    # Method diserang: Menerima damage
    def diserang(self, damage):
        self.hp -= damage
        print(f"{self.name} terkena damage {damage}. Sisa HP: {self.hp}")


# Membuat objek hero
hero1 = Hero("Layla", 100, 20)
hero2 = Hero("Zilong", 120, 15)

# Output pertarungan
print("\n--- Pertarungan Dimulai ---")
hero1.serang(hero2)   # Layla menyerang Zilong
hero2.serang(hero1)   # Zilong membalas
print("\n--- Pertarungan Berakhir ---")
# Perhatikan parameter lawan pada method serang. Parameter tersebut menerima sebuah objek utuh, bukan hanya string nama. Mengapa ini penting? 
# Karena dengan menerima objek utuh, method serang dapat mengakses dan memodifikasi atribut serta memanggil method dari objek lawan tersebut,
# seperti yang terlihat pada pemanggilan lawan.diserang(self.attack_power).