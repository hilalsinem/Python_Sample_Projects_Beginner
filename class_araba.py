class Araba:
    def __init__(self, isim, model, hız):
        self.isim = isim
        self.model = model
        self.hız = hız
    def tanit(self):
        print("Benim adım: ", self.isim)
        print("Benim modelim: ", self.model)
        print("Benim hızım: ", self.hız)
        
HZ_Maşi = Araba("Hz.Maşi", "2025", 100)
HZ_Macha = Araba("Hz.Macha", "2025", 150)
HZ_Maşi.tanit()
HZ_Macha.tanit()
#özellikleri kullanıcıya sorarak alalım
#arabanın ismi ne?
#arabanın modeli ne?
#arabanın hızı nedir?

