class Employee:
    """Clasa de baza comuna pentru toti angajatii"""
    emp_count = 0

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
        self.tasks = {}
        Employee.emp_count += 1

    def display_employee(self):
        print(f"Nume angajat: {self.name}, Salariu: {self.salary}")


class Manager(Employee):
    """Clasa Manager care mosteneste clasa Employee"""
    mgr_count = 0

    def __init__(self, name, salary, task, position, department):
        super().__init__(name, salary)
        self.tasks = task
        self.position = position
        # Prefixam departamentul cu ID-ul echipei (E23) si numele de familie separate prin '_'
        self.department = f"E23_{department}"
        Manager.mgr_count += 1

    def display_employee(self):
        # Deoarece X = 16 si X % 6 == 4, afisam doar pozitia
        print(f"Pozitie Manager: {self.position}")


def rezolvare_problema_1():
    X = len("Bianca-Ana-Maria")  # 16
    Y = len("Mihart")            # 6

    print("Rezolvare Problema 1")
    print(f"X = {X}, Y = {Y}, X % 6 = {X % 6}")

    # Cream obiecte Employee
    emp1 = Employee("Alin", 5000)
    emp2 = Employee("Elena", 5500)

    # Cream Y/5 obiecte Manager (6/5 = 1 obiect) cu Y/6 taskuri (6/6 = 1 task)
    mgr1 = Manager(
        name="Bianca-Ana-Maria Mihart",
        salary=9000,
        task={"T1": "Coordonare proiect"},
        position="Team Lead",
        department="Mihart_Boicea"
    )

    # Apelam display_employee pentru toate obiectele
    print("\nAfisare angajati:")
    emp1.display_employee()
    emp2.display_employee()

    print("\nAfisare manageri:")
    mgr1.display_employee()

    # Afisam atributul emp_count pentru o instanta Employee si una Manager
    print("\nNumar total angajati (prin instanta emp1):", emp1.emp_count)
    print("Numar total angajati (prin instanta mgr1):", mgr1.emp_count)
    print("Numar total manageri (prin clasa Manager):", Manager.mgr_count)


if __name__ == "__main__":
    rezolvare_problema_1()
