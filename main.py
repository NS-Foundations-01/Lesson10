from mahsulotlar import products


savatcha = {}


while True:
    print("""
======= MENU ========
1. Mahsulotlar
2. Mahsulotni qidirish
3. Savatchaga qo'shish
4. Savatchadan olish
5. Sotib olish
0. Chiqish
=====================
""")

    menu = int(input("Menuni kiriting -> "))


    if menu == 1:
        for key, product in products.items():
            print("ID:", key)
            print("Nomi:", product["name"])
            print("Narxi:", product["price"])
            print("Soni:", product["quantity"])
            print("----------------------")
         
    elif menu == 2:
        mahsulot = str(input("Mahsulotni kiriting -> "))
        for key, product in products.items():
            mahsulot1 = mahsulot.title()
            if mahsulot1==product['name']:
                print("ID:", key)
                print("Nomi:", product["name"])
                print("Narxi:", product["price"])
                print("Soni:", product["quantity"])
                print("----------------------")

    elif menu == 3:
        mahsulot = str(input("Mahsulotni kiriting -> "))
        for key, product in products.items():
            mahsulot1 = mahsulot.title()
            if mahsulot1==product['name']:
                pass




