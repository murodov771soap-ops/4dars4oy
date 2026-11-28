class Murabiy:
    def __init__(self, ism: str, sport: str):
        self.ism = ism
        self.sport = sport

    def malumot(self) -> str:
        return f"{self.ism} - {self.sport}"

class Sportchi:
    def __init__(self, ism: str, yosh: int, murabiy: Murabiy):
        self.ism = ism
        self.yosh = yosh
        self.murabiy = murabiy

    def malumot(self) -> str:
        return f"{self.ism} ({self.yosh} yosh) - murabiy: {self.murabiy.malumot()}"

    def saqlash(self, fayl_nomi: str = "sportchilar.txt") -> None:
        with open(fayl_nomi, "a", encoding="utf-8") as fayl:
            fayl.write(self.malumot() + "\n")

murabiy1 = Murabiy("Pep Guardiola", "Futbol")
murabiy2 = Murabiy("Xabib Nurmagomedov", "MMA")

sportchi1 = Sportchi("Mbappe", 25, murabiy1)
sportchi2 = Sportchi("Erling Haaland", 24, murabiy1)
sportchi3 = Sportchi("Islam Makhachev", 32, murabiy2)
sportchi4 = Sportchi("Umar Nurmagomedov", 28, murabiy2)

sportchilar = [sportchi1, sportchi2, sportchi3, sportchi4]

for sportchi in sportchilar:
    print(sportchi.malumot())
    sportchi.saqlash()
    
print("\n--- sportchilar.txt tarkibi ---")
with open("sportchilar.txt", "r", encoding="utf-8") as fayl:
    print(fayl.read())