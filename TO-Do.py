import os


NUME_FILE = "task.txt"


def clear_screen():
    print("\n------------------------------------")
    clear = input("Daca doriti sa reveniti in meniu apasati 'e':")
    if clear == 'e':
        os.system('cls')


def display_meniu():
        print("\n===Meniu===")
        print("1.Adaugare task")
        print("2.Afisare task")
        print("3.Modificare stare task")
        print("4.Stergere task")
        print("0.Iesire")

def adaugare():
    try:
        with open(NUME_FILE, "a", encoding="utf-8") as file:
            task = input("Introduceti taskul:").strip()
            if task:
                file.write(task + "\n" )
            else:
                print("Nu putesti pastra un task gol")
    except FileNotFoundError:
        print("Fisierul nu exista")

def afisare():
    try:
        with open(NUME_FILE,"r",encoding="utf-8") as file:
            taskuri = file.readlines()

        if not taskuri:
            print("------------------")
            print("|Task meneger gol|")
            print("------------------")
            return 
        
        for index,value in enumerate(taskuri,start=1):
            print("------------------------------------")
            print(f"{index}. {value.strip()}")


    except FileNotFoundError:
        print("--------------------")
        print("|Fisierul nu exista|")
        print("--------------------")


def modificare():
    with open(NUME_FILE,"r",encoding="utf-8") as file:
        taskuri = file.readlines()

    if not taskuri:
        print("------------------")
        print("|Task meneger gol|")
        print("------------------")
        return

        afisare()


    try:
        nr = int(input("Introdu numarul taskului: "))

        if 1 <= nr <= len(taskuri):
            linie = taskuri[nr - 1]

            if "not done" in linie:
                linie = linie.replace("not done", "done")
            else:
                linie = linie.strip() + " | done\n"

            taskuri[nr - 1] = linie

            with open(NUME_FILE, "w", encoding="utf-8") as file:
                file.writelines(taskuri)

            print("Task actualizat!")

        else:
            print("Numar invalid")

    except ValueError:
        print("Introdu un numar valid")


def stergere():
    with open(NUME_FILE, "r", encoding="utf-8") as file:
        taskuri = file.readlines()

    if not taskuri:
        print("------------------")
        print("|Task meneger gol|")
        print("------------------")
        return

    afisare()

    try:
        print("--------------------------------------------------")           
        nr = int(input("|Introduceti numarul taskului de sters |:"))
        print("-------------------------------------------------")   

        if 1 <= nr <= len(taskuri):
            taskuri.pop(nr - 1)

        with open(NUME_FILE,"w", encoding = "utf-8") as file:
            file.writelines(taskuri)

        print("------------")
        print("|Task sters|")
        print("------------")


    except ValueError:
        print("---------------------------")   
        print("|Introduceti un numar corect|")   
        print("---------------------------")   

def meniu():
    while True:
        display_meniu()
        alegere = int(input("Introduceti numarul pentru operatiunea dorita: "))
        if alegere == 1:
            adaugare()
            clear_screen()
            
        elif alegere == 2:
            afisare()
            clear_screen()

        elif alegere == 3:
            modificare()
            clear_screen()

        elif alegere == 4:
            stergere()
            clear_screen()

        elif alegere == 0:
            print("--------------------------")   
            print("Multumesc pentru utilizare|")
            print("--------------------------")   
            break

if __name__ == "__main__":
    meniu()