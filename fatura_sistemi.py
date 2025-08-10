print("Faturaları hesapla")
print("******************")

#elektrik, su, doğalgaz, aidat

#kullanıcıdan her bir faturanın ücretini alıp fonksiyonda toplıycam

def fatura_toplama(elektrik,su,dogalgaz,aidat):
    toplam = elektrik + su + dogalgaz + aidat
    return toplam

e=int(input("Elektrik faturanız? "))
s=int(input("Su faturanız? "))
d=int(input("Doğalgaz faturanız? "))
a=int(input("Aidatınız? "))

faturalar = fatura_toplama(e,s,d,a)
print("Aylık faturan: ", faturalar)