import json
import requests

def dish_fetch(num):
    try:
        response = requests.get("https://api-colombia.com/api/v1/TypicalDish")
        typical_dishes = json.loads(response.content)

        for dish in typical_dishes:
            if dish["id"] == num:
                return dish
    except requests.RequestException:
        pass
    return {
        "id": num,
        "name": f"Plato tipico #{num}",
        "description": "Informacion no disponible en este momento."
    }

def main():
  
  print("MENU DE PLATOS TIPICOS DE COLOMBIA")
  try:
        opcion = int(input("Ingresa el número del plato que deseas consultar (1 - 68): "))
        plato = dish_fetch(opcion)
        print(f"\nPlato tipico: {plato['id']}")
        print(f"Nombre: {plato['name']}")
        print(f"Proveniente del departamendo de: {plato['department']['name1']}")
        print(f"Descripcion: {plato['description']}")
        
  except ValueError:
        print("Error: Por favor ingresa un número entero válido.")

if __name__=="__main__":
  main()