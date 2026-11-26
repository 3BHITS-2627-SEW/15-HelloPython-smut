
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

    
    pass



if __name__ == "__main__":
    main()
