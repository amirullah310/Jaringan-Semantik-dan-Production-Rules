class Animal:
    def __init__(self):
        self.is_a = "Living Being"
        self.breathe = "Air"

    def tampilkan_info(self):
        print(f"\n[ {self.__class__.__name__} ]")
        print(f"  BREATHE : {self.breathe}")

class Bird(Animal):
    def __init__(self):
        super().__init__()
        self.is_a = "Animal"
        self.has = "Wings"
        self.travel = "Fly"

    def tampilkan_info(self):
        super().tampilkan_info()
        print(f"  IS-A  : {self.is_a}")
        print(f"  HAS   : {self.has}")
        print(f"  TRAVEL: {self.travel}")

class Canary(Bird):
    def __init__(self):
        super().__init__()
        self.is_a = "Bird"

class Penguin(Bird):
    def __init__(self):
        super().__init__()
        self.is_a = "Bird"
        # Melakukan OVERRIDE (menimpa) kemampuan travel
        self.travel = "Walk"

class Tweety(Canary):
    def __init__(self):
        super().__init__()
        self.is_a = "Canary"

if __name__ == "__main__":
    print("JARINGAN SEMANTIK")
    
    # Membuat objek/instance
    binatang = Animal()
    burung = Bird()
    kenari = Canary()
    pinguin = Penguin()
    tweety = Tweety()

    # Menampilkan info (melihat hasil pewarisan)
    binatang.tampilkan_info()
    burung.tampilkan_info()
    kenari.tampilkan_info()
    pinguin.tampilkan_info()
    tweety.tampilkan_info()
