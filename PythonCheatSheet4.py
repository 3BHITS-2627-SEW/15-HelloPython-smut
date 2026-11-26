
# Null = None

def main() -> None:
    print("Griasti")

    # Tupel:
    # Exkurs INSY: Movie (1, 'Titanic', 1997, 'USA')
    einTupel : tuple = (1, "Titanic", 1997, "USA")
    print("Film-Name: ",einTupel[1])


    # einTupel[1] = "Heidi" -> Geht nicht
    print("Das TupeL: ",einTupel)

    #entpacken
    id, titel, jahr, land = einTupel
    
    print(f"Film mit ID {id} lautet {titel} und wurde {jahr} in {land} produziert!")

    #erzeuge für den film ein dictionary
    einDictonary : dict = { }
    # speichere Werte in dem Dict
    einDictonary["id"] = id
    einDictonary["titel"] = titel
    einDictonary["jahr"] = jahr
    einDictonary["land"] = land
    einDictonary["null"] = None
    print("Unser Dictionary: ", einDictonary)

    DATEIPFAD = "eineDatei.txt"
    datei = None
    try:
        datei = open(DATEIPFAD, "r",encoding="utf-8")
        inhalt = datei.readlines()
        print("Datei INhalt: ",inhalt)

        # werfe eine ausnahme
        #raise Exception("wir haben fehler produziert!!")

        datei.close()
    except FileNotFoundError as fehler:
        print("Ein Fehler: ")
        print(fehler)

    except Exception as allgemeinerFehler:
        print("ein allgemeiner Fehler ist aufgetreten")
        print(allgemeinerFehler)

    finally:
        if(datei != None):
            datei.close()
            print("Datei wurde erfolgreich geschlossen")

    #teste programm mit echo $?
    #0 = erfolg
    #1 = abgestürzt
    

    # wir wollen in die Datei schreiben 
    # wir testen jetzt alternative zu try-except-finally
    # stattdessen nehemn wir with, kümmert sich um schließen

    with open(DATEIPFAD, "a", encoding=("utf-8")) as datei2:
        datei2.write("Hallo aus dem Python programm\n")
        datei2.writelines(["Hallo\n", "weitere\n", "Zeilen!!\n"])
        datei2.write(str(einDictonary))
        pass
        #hier kann ich zugreifen auf datei



    
    pass



if __name__ == "__main__":
    main()
