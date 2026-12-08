
# ==========================================
# PROGRAMA PRINCIPAL
# PROGRAMACION ORIENTADA A OBJETOS
# ==========================================

# Importamos la clase Mascota
from mascota import Mascota

# Creamos el primer objeto
mascota1 = Mascota("Princesa", "Perro", 3)

# Creamos el segundo objeto
mascota2 = Mascota("Michi", "Gato", 2)

# Mostramos la informacion de la primera mascota
print("***** PRIMERA MASCOTA *****")
mascota1.mostrar_informacion()
mascota1.hacer_sonido()

# Mostramos la informacion de la segunda mascota
print("\n***** SEGUNDA MASCOTA *****")
mascota2.mostrar_informacion()
mascota2.hacer_sonido()
