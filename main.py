# 4-m
i = input("Chiroq rangini tanlang: ")

if i == "qizil":
    print("toxtang")
elif i == "sariq":
    print("tayorlamg")
elif i == "yashil":
    print("yuring")


# 5-m
i = int(input("Mbps kirit: "))

if i == 100:
    print("Ajoyib tezlik")
elif i <= 50 or i < 100:
    print("Tezlik yaxshi")
elif i <= 10 or i > 50:
    print("Tezlik past")
else:
    print("Bu tezlik bilan ishlab bolmaydi!")



# 6-m
i = int(input("Baho kirit: "))

if i >= 90:
    print("A'lo")
elif i <= 75 or i <= 89:
    print("Yaxshi")
elif i > 50 or i <= 74:
    print("Qoniqarli")
elif i >= 50:
    print("Yiqldingiz")

