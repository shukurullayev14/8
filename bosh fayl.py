dictionary = {
    "ism": "hojiakbar",
    "yosh": 14,
    "tugilgan yili": 2010,
    "shahri": "Tashkent",
    "ishlash joyi": "nomalum",
    "davlat": "Uzbekistan"
}
print(dictionary)
#2
a=input("kalitni kiriting: ")
b=print(dictionary.get(a))
#3
a=print(dictionary.pop("davlat"))
#4
print(dictionary.keys())
print(dictionary.values())
#5
for key, value in dictionary.items():
    print(key, value)
#5.Dictionary ustida for sikli yordamida barcha elementlarni ekranga chiqarish.