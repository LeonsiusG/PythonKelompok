# Parent Class
class Hero:
    def __init__(self, name, hp, attack_power):
        self.name = name
        self.hp = hp
        self.attack_power = attack_power

    def info(self):
        print(f"{self.name} [Hero] | HP: {self.hp} | ATK: {self.attack_power}")

    def serang(self, lawan):
        print(f"{self.name} menyerang {lawan.name}!")
        lawan.diserang(self.attack_power)

    def diserang(self, damage):
        self.hp -= damage
        print(f"{self.name} menerima {damage} damage! Sisa HP: {self.hp}")


# Child Class (Inheritance)
class Mage(Hero):
    def __init__(self, name, hp, attack_power, mana):
        # Memanggil constructor parent
        super().__init__(name, hp, attack_power)
        self.mana = mana

    def info(self):
        print(f"{self.name} [Mage] | HP: {self.hp} | ATK: {self.attack_power} | Mana: {self.mana}")

    # Skill khusus Mage
    def skill_fireball(self, lawan):
        if self.mana >= 20:
            print(f"{self.name} menggunakan Fireball ke {lawan.name}!")
            self.mana -= 20
            lawan.diserang(self.attack_power * 2)  # Damage 2x
        else:
            print(f"{self.name} gagal skill! Mana tidak cukup.")


# -- Main Program --
print("\n--- Update Class Hero ---")

eudora = Mage("Eudora", 80, 30, 100)
balmond = Hero("Balmond", 200, 10)

eudora.info()
balmond.info()

eudora.serang(balmond)       # Serangan biasa (warisan)
eudora.skill_fireball(balmond)  # Skill Mage
