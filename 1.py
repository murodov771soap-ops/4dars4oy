modul = __import__("2")
Murabiy = modul.Murabiy
Sportchi = modul.Sportchi

m2 = Murabiy("Carlo Ancelotti", "Futbol")
s2 = Sportchi("Jude Bellingham", 21, m2)

print(m2.malumot())
print(s2.malumot())
s2.saqlash()