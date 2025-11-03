class Telefon:
    def __init__(self, brend, model, batareya):
        self.brend = brend
        self.model = model
        self.batareya = batareya 

    def batareya_korsat(self):
        return f"{self.brend} {self.model} batareyasi: {self.batareya}%"

    def zaryadla(self, miqdor):
        if miqdor < 0:
            return "Xatolik: miqdor manfiy bo‘lmasin!"
        self.batareya += miqdor
        if self.batareya > 100:
            self.batareya = 100
        return f"Zaryadlashdan so‘ng batareya: {self.batareya}%"

tel1 = Telefon("Samsung", "Galaxy S23", 45)

print(tel1.batareya_korsat())   
print(tel1.zaryadla(30))         
print(tel1.batareya_korsat())     
