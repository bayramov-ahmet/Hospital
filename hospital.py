class Patient:
    def __init__(self, name, diagnosis):
        self.name = name
        self.diagnosis = diagnosis
        self.treatments = []
        self.discharged = False

patients = []

while True:
    print("\n--- СИСТЕМА «БОЛЬНИЦА» ---")
    print("1. Регистрация пациента")
    print("2. Назначить лечение (Врач)")
    print("3. Выполнить назначение (Медсестра / Врач)")
    print("4. Выписать пациента (окончательный диагноз)")
    print("5. Список пациентов")
    print("0. Выход")

    choice = input("Выберите действие: ")

    if choice == "1":
        name = input("Имя пациента: ")
        diag = input("Первичный диагноз: ")
        patients.append(Patient(name, diag))
        print("Пациент зарегистрирован!")

    elif choice == "2":
        name = input("Имя пациента: ")
        for p in patients:
            if p.name == name and not p.discharged:
                t_type = input("Тип назначения (лекарство / процедура / операция): ")
                p.treatments.append({"type": t_type, "done": False})
                print("Назначение добавлено!")

    elif choice == "3":
        role = input("Кто выполняет? (врач / медсестра): ")
        name = input("Имя пациента: ")
        for p in patients:
            if p.name == name:
                for t in p.treatments:
                    if not t["done"]:
                        if role == "медсестра" and t["type"] == "операция":
                            print("Ошибка: медсестра не может проводить операции!")
                        else:
                            t["done"] = True
                            print(f"Выполнено: {t['type']}")

    elif choice == "4":
        name = input("Имя пациента: ")
        for p in patients:
            if p.name == name:
                p.diagnosis = input("Окончательный диагноз: ")
                p.discharged = True
                print("Пациент выписан из больницы!")

    elif choice == "5":
        for p in patients:
            status = "Выписан" if p.discharged else "На лечении"
            print(f"Пациент: {p.name} | Диагноз: {p.diagnosis} | Статус: {status}")

    elif choice == "0":
        break