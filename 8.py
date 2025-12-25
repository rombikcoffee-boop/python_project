import os

# --- إعدادات الملف ---
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FILE_PATH = os.path.join(BASE_DIR, "customers.txt")

# --- قائمة العملاء في الذاكرة ---
customers = []

# --- الدوال (Functions) ---

def load_customers():
    """تحميل العملاء من الملف عند بدء البرنامج"""
    if not os.path.exists(FILE_PATH):
        return
    with open(FILE_PATH, "r", encoding="utf-8") as file:
        for line in file:
            name, phone = line.strip().split(",")
            customers.append({"name": name, "phone": phone})

def save_all_customers():
    """حفظ كل العملاء الموجودين في الذاكرة إلى الملف"""
    with open(FILE_PATH, "w", encoding="utf-8") as file:
        for c in customers:
            file.write(f"{c['name']},{c['phone']}\n")

def add_customer():
    """إضافة عميل جديد"""
    name = input("ادخل اسم العميل: ")
    phone = input("ادخل رقم جواله: ")
    customers.append({"name": name, "phone": phone})
    with open(FILE_PATH, "a", encoding="utf-8") as file:
        file.write(f"{name},{phone}\n")
    print("✔ تم إضافة العميل بنجاح!")

def show_customers():
    """عرض كل العملاء"""
    if not customers:
        print("❗ لا يوجد عملاء.")
        return
    print("\n📋 قائمة العملاء:")
    for c in customers:
        print(f"- الاسم: {c['name']} | الجوال: {c['phone']}")

def delete_customer():
    """حذف عميل بالاسم"""
    name_to_delete = input("ادخل اسم العميل للحذف: ")
    global customers
    customers = [c for c in customers if c["name"] != name_to_delete]
    save_all_customers()
    print("🗑 تم حذف العميل (إن وُجد).")

def edit_customer():
    """تعديل بيانات عميل موجود"""
    name_to_edit = input("ادخل اسم العميل الذي تريد تعديله: ")
    found = False
    for i, c in enumerate(customers):
        if c["name"] == name_to_edit:
            found = True
            print(f"\nتعديل بيانات العميل: {c['name']}")
            new_name = input(f"الاسم الجديد (اضغط Enter للاحتفاظ بـ '{c['name']}'): ")
            new_phone = input(f"رقم الجوال الجديد (اضغط Enter للاحتفاظ بـ '{c['phone']}'): ")
            if new_name:
                customers[i]['name'] = new_name
            if new_phone:
                customers[i]['phone'] = new_phone
            save_all_customers()
            print("✏️ تم تعديل بيانات العميل بنجاح!")
            break
    if not found:
        print("❗ لم يتم العثور على عميل بهذا الاسم.")

# --- البرنامج الرئيسي ---
def main():
    print("... جاري تحميل القائمة الرئيسية ...")
    load_customers()
    while True:
        print("\n========== قائمة الخيارات ==========")
        print("1. إضافة عميل جديد")
        print("2. عرض كل العملاء")
        print("3. حذف عميل")
        print("4. تعديل بيانات عميل")
        print("5. إنهاء البرنامج")
        print("----------------------------------")
        
        choice = input("اختر رقم الخيار: ")

        if choice == "1":
            add_customer()
        elif choice == "2":
            show_customers()
        elif choice == "3":
            delete_customer()
        elif choice == "4":
            edit_customer()
        elif choice == "5":
            print("👋 شكراً لك، مع السلامة.")
            break
        else:
            print("⚠ الرقم اللي اخترته غير موجود، حاول تاني.")

# --- تشغيل البرنامج ---
main()