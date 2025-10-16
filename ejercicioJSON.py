import json,os

def lista_de_aprendices():
    aprendices = []
    print("!Bienvenido a mi otro programa parcerito, vuelve y juega lo mismo")
    while True:
        menu = input(f"1-Agregar Aprendiz. \n2-Actualizar datos de aprendiz. \n3-leer datos. \n4-Eliminar aprendiz. \n5-salir. \n")
        match menu:
            case "1":
                with open('aprendiz.json', 'w', encoding="utf-8") as f:
                    while True:
                        nombre = input("Nombre: ").capitalize()
                        apellido = input("Apellido: ").capitalize()
                        direccion = input("Direccion: ").capitalize()
                        telefono = input("Telefono: ")
                        ficha = input("Ficha: ")
                        usuario = {
                            "Nombre": nombre,
                            "Apellido": apellido,
                            "Direccion": direccion,
                            "Telefono": telefono,
                            "Ficha": ficha
                        }
                        aprendices.append(usuario)
                        salir = input("Desea agregar mas aprendizces? o salir :\n 1-Continuar \n 2-Salir ")
                        if salir == "2":
                            break
                    json.dump(aprendices, f, indent=4, ensure_ascii=False)
            case "2":
                try:
                    with open("aprendiz.json", "r", encoding="utf-8") as f:
                        aprendices = json.load(f)
                except FileNotFoundError:
                    print("No hay nigun registros para actualizar.")
                    continue

                dato = input(
                    "Ingrese el nombre del dato a modificar (Nombre, Apellido, Direccion, Telefono, Ficha): ").capitalize()
                buscar = input(f"Ingrese el valor actual del dato '{dato}': ").capitalize()
                nuevo_valor = input(f"Ingrese el nuevo valor para '{dato}': ").capitalize()

                actualizado = False
                for usuario in aprendices:
                    if usuario.get(dato) == buscar:
                        usuario[dato] = nuevo_valor
                        actualizado = True

                if actualizado:
                    with open("aprendices.json", "w", encoding="utf-8") as f:
                        json.dump(aprendices, f, indent=4, ensure_ascii=False)
                    print("Registro actualizado correctamente.")
                else:
                    print("No se encontró ningún registro con ese valor.")

            case "3":
                try:
                    with open("aprendiz.json", "r", encoding="utf-8") as f:
                        aprendices = json.load(f)
                        for usuario in aprendices:
                            print(usuario)
                except FileNotFoundError:
                    print("No hay ningun registros para mostrar.")

            case "4":
                if os.path.exists("aprendiz.json"):
                    with open("aprendiz.json", "r", encoding="utf-8") as f:
                        aprendices = json.load(f)
                else:
                    print("No hay registros para eliminar.\n")
                    continue

                dato = input(
                    "Ingrese el dato por el que desea eliminar (Nombre, Apellido, Direccion, Telefono, Ficha): ").capitalize()
                valor = input(f"Ingrese el dato '{dato}' a eliminar: ").capitalize()

                encontrar = [u for u in aprendices if u.get(dato) == valor]

                if encontrar:
                    print(f"Se encontraron {len(encontrar)} registro(s) con {dato} = {valor}")
                    confirmar = input("¿Desea eliminar estos registros? 1.si 2 no: ").lower()
                    if confirmar == "1":
                        aprendices = [u for u in aprendices if u.get(dato) != valor]
                        with open("aprendices.json", "w", encoding="utf-8") as f:
                            json.dump(aprendices, f, indent=4, ensure_ascii=False)
                        print("Registro eliminado correctamente.\n")
                    else:
                        print("Eliminación cancelada.\n")
                else:
                    print("No se encontró ningún registro con ese valor.\n")

            case "5":
                print("Saliendo del sistema...")
                break
            case _:
                print("Opción no válida, por favor intente de nuevo.")

def main():
    lista_de_aprendices()
if __name__ == '__main__':
    main()