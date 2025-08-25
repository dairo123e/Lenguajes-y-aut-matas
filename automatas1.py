#se ingresan las variables 
alfabeto={"a","b"}
lenguaje={"a","b","ab","ba","aa"}
#se pide al usuario que ingrese una palabra para repetir el programa o cerrarlo 
while input("Ingrese 's' para continuar o 'l' para terminar el programa: ")=="s":
    #se ingresa la palabra del usuario, se guarda en la variable palabra y se valida por medio de un if
    palabra= input("Ingrese una palabra: ")
    if palabra in lenguaje:
        print("La palabra pertenece al lenguaje.")
    else:
        print("La palabra no pertenece al lenguaje.")