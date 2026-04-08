print ("EvaluaciOn N°1 Programación y Redes Virtualizadas")
print ("Integrante Ivo Muñoz")

nombre = input("Ingrese su nombre: ")
apellido = input("Ingrese su apellido: ")
seccion = input("Ingrese su numero de seccion: ")
sede = input("Ingrese su sede: ")

print("\n--- Información Registrada ---")
print(f"Usuario: {nombre} {apellido}")
print(f"Seccion: {seccion} | Sede: {sede}")

while True:
    entrada = input("Ingrese el numero de ACL a consultar (o escriba 'salir'): ")


    if entrada.lower() == "salir":
        print("Cerrando el programa.")
        break
    try:
        acl =int(entrada)

        if (acl >= 1 and acl <= 99) or (acl >= 1300 and acl <= 1399):
            print(f"El numero {acl} corresponde a una ACL Estandar.")

        elif (acl >= 100 and acl <= 199) or (acl >= 2000 and acl <= 2699):
            print(f"El numero {acl} corresponde a una ACL Extendida.")


    except ValueError:
        print("Error: Entrada no valida. Por favor, ingrese un numero entero o 'salir'.")