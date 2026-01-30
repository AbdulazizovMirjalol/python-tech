from datetime import datetime

# Malumotlar

products = {
    "Oshxona texnikasi": [
        {"id": 1, "nom": "Blender", "narx": 450000, "aksiya": True},
        {"id": 2, "nom": "Mikser", "narx": 380000, "aksiya": False},
        {"id": 3, "nom": "Elektr pech", "narx": 2500000, "aksiya": True},
    ],
    "Tozalash uskunalari": [
        {"id": 4, "nom": "Changyutgich", "narx": 1800000, "aksiya": False},
        {"id": 5, "nom": "Robot changyutgich", "narx": 4200000, "aksiya": True},
    ],
    "Aqlli uy texnikasi": [
        {"id": 6, "nom": "Smart kamera", "narx": 1200000, "aksiya": False},
        {"id": 7, "nom": "Aqlli signalizatsiya", "narx": 3000000, "aksiya": True},
    ]
}

cart = []
customers = []
orders = []

# OOP qismi

class Membership:
    def get_discount(self):
        return 0

class Bronze(Membership):
    def get_discount(self):
        return 0.03

class Silver(Membership):
    def get_discount(self):
        return 0.07

class Gold(Membership):
    def get_discount(self):
        return 0.10

# Yordamchi

def pause():
    input("\nDavom etish uchun ENTER bosing...")

def header(title, width=40):
    title = title.upper()
    print("\n" + "=" * width)
    print(title.center(width))
    print("=" * width)

def view_products():
    """
    Mahsulotlarni ko'rish va savatchaga qo'shish menyusi.
    Foydalanuvchi avval kategoriya tanlaydi, so'ngra u kategoriyadagi mahsulotlarni ko'radi va istaganini savatchaga qo'shishi mumkin.
    """
    while True:
        header("Mahsulot kategoriyalari")
        categories = list(products.keys())

        for i, cat in enumerate(categories, 1):
            print(f"{i}. {cat}")
        print("0. Orqaga")

        choice = input("Tanlang: ")
        if choice == "0":
            return

        # Agar noto'g'ri tanlov kiritilsa, sikl boshiga qaytadi
        if not choice.isdigit() or int(choice) > len(categories):
            continue

        category = categories[int(choice) - 1]

        # Kategoriya ichidagi mahsulotlar menyusi
        while True:
            header(category)
            for p in products[category]:
                aksiya = " (AKSIYA)" if p["aksiya"] else ""
                print(f"{p['id']}. {p['nom']} - {p['narx']} so'm{aksiya}")
            print("0. Orqaga")

            pid = input("Savatchaga qo'shish uchun ID: ")
            if pid == "0":
                break

            for p in products[category]:
                if str(p["id"]) == pid:
                    cart.append(p)
                    print("✅ Savatchaga qo'shildi")
                    pause()
                    break

def search_product():
    """
    Mahsulot nomi bo'yicha qidirish funksiyasi. Foydalanuvchi qidiruv so'zini kiritadi,
    so'ngra mavjud mahsulotlar orasidan shu so'zga mos kelganlar ro'yxati chiqariladi.
    """
    while True:
        header("Qidiruv")
        query = input("Mahsulot nomi (0 - orqaga): ").lower().strip()
        if query == "0":
            return

        found = []
        for cat in products.values():
            for p in cat:
                if query in p["nom"].lower():
                    found.append(p)

        if not found:
            print("❌ Topilmadi")
            pause()
            continue

        for p in found:
            print(f"{p['id']}. {p['nom']} - {p['narx']} so'm")

        ans = input("Savatchaga qo'shilsinmi? (ha/yo'q): ").lower()
        if ans == "ha":
            cart.extend(found)
            print("✅ Qo'shildi")
            pause()

def cart_menu():
    """
    Savatcha tarkibini ko'rsatadi va foydalanuvchi bilan bog'liq harakatlarni boshqaradi:
    - Rasmiylashtirish (buyurtma berish)
    - Savatchani tozalash
    - Orqaga qaytish
    """
    while True:
        header("Savatcha")

        if not cart:
            print("Savatcha bo'sh")
            pause()
            return

        total = sum(p["narx"] for p in cart)
        for i, p in enumerate(cart, 1):
            print(f"{i}. {p['nom']} - {p['narx']} so'm")

        print(f"\nJami: {total} so'm")
        print("1. Rasmiylashtirish")
        print("2. Tozalash")
        print("0. Orqaga")

        ch = input("Tanlang: ")
        if ch == "0":
            return
        elif ch == "2":
            cart.clear()
            print("Savatcha tozalandi")
            pause()
        elif ch == "1":
            checkout(total)

def checkout(total):
    """
    Buyurtma rasmiylashtirish funksiyasi. Foydalanuvchidan ism, manzil va yetkazib berish usulini so'raydi,
    buyurtma ma'lumotlarini orders ro'yxatiga qo'shadi va savatchani tozalaydi.
    """
    header("Rasmiylashtirish")
    ism = input("Ism: ")
    manzil = input("Manzil: ")
    usul = input("1. Yetkazib berish  2. Olib ketish: ")

    order = {
        "mijoz": ism,
        "manzil": manzil,
        "mahsulotlar": cart.copy(),
        "jami": total,
        "sana": datetime.now()
    }

    customers.append({"ism": ism, "manzil": manzil})
    orders.append(order)
    cart.clear()

    print(f"\n✅ Buyurtma qabul qilindi")
    print(f"💲 Jami to'lov: {total} so'm")
    pause()

def membership_menu():
    """
    A'zolik paketlarini ko'rsatadi. Chegirma haqida qisqacha ma'lumot beradi.
    """
    header("A'zolik paketlari")
    print("1. Bronze - 3% chegirma")
    print("2. Silver - 7% chegirma")
    print("3. Gold - 10% chegirma")
    pause()

def support_menu():
    """
    Qo'llab-quvvatlash bo'limi. Foydalanuvchiga aloqa ma'lumotlarini taqdim etadi.
    """
    header("Qo'llab-quvvatlash")
    print("☎️ Tel: +998 90 000 00 00")
    print("📧 Email: support@techhouse.uz")
    pause()

def admin_panel():
    """
    Admin paneli. Parol so'raydi va to'g'ri parol kiritilganda mijozlar, buyurtmalar va joriy savatchani ko'rish imkonini beradi.
    """
    pwd = input("Admin parol: ")
    if pwd != "0920":
        print("❌ Noto'g'ri parol")
        pause()
        return

    while True:
        header("ADMIN PANEL")
        print("1. Mijozlar")
        print("2. Buyurtmalar")
        print("3. Savatchadagi mahsulotlar")
        print("0. Orqaga")

        ch = input("Tanlang: ")
        if ch == "0":
            return
        elif ch == "1":
            header("Mijozlar")
            for c in customers:
                print(c)
            pause()
        elif ch == "2":
            header("Buyurtmalar")
            for o in orders:
                print(o)
            pause()
        elif ch == "3":
            header("Savatcha (hozirgi)")
            for p in cart:
                print(p)
            pause()

def login():
    """
    Dasturning boshida foydalanuvchini ro'yxatdan o'tkazish yoki tizimga kirish funksiyasi.
    Foydalanuvchidan ism, familiya va telefon raqamini so'raydi va keyin asosiy menyuga o'tkazadi.
    """
    header("Ro'yxatdan o'tish / Tizimga kirish")
    ism = input("Ism: ")
    familiya = input("Familiya: ")
    telefon = input("Telefon raqami: ")
    
    customers.append({"ism": ism, "familiya": familiya, "telefon": telefon})
    print(f"\nXush kelibsiz, {ism} {familiya}!")
    pause()

def main_menu():
    """
    Asosiy dastur menyusi. Foydalanuvchi ro'yxatdan o'tgach, ushbu menyuda mahsulotlarni ko'rish,
    qidirish, savatchani ko'rish, a'zoliklar, qo'llab-quvvatlash yoki admin paneliga kirishi mumkin.
    """
    while True:
        header("TECH HOUSE")
        print("1. Mahsulotlarni ko'rish")
        print("2. Qidirish")
        print("3. Savatcha")
        print("4. A'zolik")
        print("5. Qo'llab-quvvatlash")
        print("6. Admin panel")
        print("0. Chiqish")

        choice = input("Tanlang: ")

        if choice == "1":
            view_products()
        elif choice == "2":
            search_product()
        elif choice == "3":
            cart_menu()
        elif choice == "4":
            membership_menu()
        elif choice == "5":
            support_menu()
        elif choice == "6":
            admin_panel()
        elif choice == "0":
            print("\nBizni tanlaganingiz uchun tashakkur!")
            break


if __name__ == "__main__":

    login()
    main_menu()