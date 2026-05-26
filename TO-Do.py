import os
import json

NUME_FILE = "new.json"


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


def incarcare_taskuri():
    try:
        with open(NUME_FILE,"r",encoding="utf-8") as file:
            return json.load(file) 

    except(FileNotFoundError,json.JSONDecodeError):
        return []


def salveaza_taskuri(taskuri):
    with open(NUME_FILE,"w",encoding="utf-8") as file:
        json.dump(taskuri,file,indent=4,ensure_ascii=False)


def adaugare():
    taskuri = incarcare_taskuri()

    task = input("Introduceti taskul:").strip()

    if task:
        taskuri.append({
                "task":task,
                "status": "not done"
            })
        salveaza_taskuri(taskuri)
    else:
        print("Nu puteti pastra un task gol")


def afisare():
    
        taskuri = incarcare_taskuri()

        if not taskuri:
            print("------------------")
            print("|Task meneger gol|")
            print("------------------")
            return 
        
        for index,value in enumerate(taskuri,start=1):
            print("------------------------------------")
            print(f"{index}. {value['task']} | {value['status']} ")


def modificare():
    taskuri = incarcare_taskuri()

    if not taskuri:
        print("------------------")
        print("|Task meneger gol|")
        print("------------------")
        return

        afisare()

    try:
        nr = int(input("Introdu numarul taskului: "))

        if 1 <= nr <= len(taskuri):
            taskuri[nr - 1] ["status"] = "done"
            salveaza_taskuri(taskuri)

            print("----------------")
            print("Task actualizat!")
            print("----------------")
        else:
            print("------------")
            print("Numar invalid")
            print("------------")

    except ValueError:
        print("Introdu un numar valid")


def stergere():

    taskuri = incarcare_taskuri()

    if not taskuri:
        print("------------------")
        print("|Task meneger gol|")
        print("------------------")
        return


    try:
        print("--------------------------------------------------")           
        nr = int(input("|Introduceti numarul taskului de sters |:"))
        print("-------------------------------------------------")   

        if 1 <= nr <= len(taskuri):
            taskuri.pop(nr - 1)
            salveaza_taskuri(taskuri)
            print("------------")
            print("|Task sters|")
            print("------------")

        else:
            print("------------")
            print("Numar invalid")
            print("------------")


    except ValueError:
        print("---------------------------")   
        print("|Introduceti un numar corect|")   
        print("---------------------------")   

def meniu():
    while True:
        display_meniu()

        try:
            alegere = int(input("Introduceti numarul pentru operatiune: "))
        except ValueError:
            print("Introdu un numar valid!")
            continue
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