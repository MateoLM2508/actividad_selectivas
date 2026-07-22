consulta = input("ingrese nombre de artista, pelicula o serie:").lower()

match consulta:
    case "inception":
        info = "pelicula de ciencias ficcion dirigida por christopher Nolan."
    case "beatles":
        info = "banda britanica de rock formada en 1960."
    case "rick and morty":
        info = "serie animada de comedia y ciencia ficcion."
    case "stranger thing":
        info = "serie de terror y ciencia ficcion de netflix."
    case "avengers":
        info = "pelicula de superheroes de MCU."
    case _:
        info = "no se encontro informacion."
       
print("informacion:", info)            
            
                    