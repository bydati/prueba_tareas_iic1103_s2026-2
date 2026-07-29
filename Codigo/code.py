# Rellenar con el código solución

import random

class Lamina:
    def __init__(self, id_lamina, nombre, pais, tipo):
        self.id_lamina = int(id_lamina)
        self.nombre = nombre
        self.pais = pais
        self.tipo = tipo

    def __repr__(self):
        return f"{self.nombre} ({self.pais} - {self.tipo})"

class Album:
    def __init__(self, catalogo):
        self.catalogo = catalogo  # Lista de objetos Lamina
        self.pegadas = []         # Lista de objetos Lamina
        self.repetidas = []       # Lista de objetos Lamina

    def cargar_coleccion(self, ruta_archivo):
        with open(ruta_archivo, "r", encoding="utf-8") as archivo:
            for linea in archivo:
                linea = linea.strip()
                if linea != "":
                    datos = linea.split(",")
                    id_lamina = int(datos[0])
                    nombre = datos[1]
                    pais = datos[2]
                    tipo = datos[3]
                    
                    nueva_lamina = Lamina(id_lamina, nombre, pais, tipo)
                    
                    # Verificamos si ya está pegada usando el id_lamina
                    esta_pegada = False
                    for pegada in self.pegadas:
                        if pegada.id_lamina == nueva_lamina.id_lamina:
                            esta_pegada = True
                            break
                    
                    if esta_pegada:
                        self.repetidas.append(nueva_lamina)
                    else:
                        self.pegadas.append(nueva_lamina)

    def abrir_sobre(self):
        # Selecciona 5 láminas aleatorias de la lista catalogo
        # random.choices saca elementos con reemplazo (pueden salir repetidas en el mismo sobre)
        laminas_sobre = random.choices(self.catalogo, k=5)
        
        for lam_sobre in laminas_sobre:
            # Creamos una nueva instancia para no mezclar referencias de memoria con el catálogo
            nueva_lam = Lamina(lam_sobre.id_lamina, lam_sobre.nombre, lam_sobre.pais, lam_sobre.tipo)
            
            esta_pegada = False
            for pegada in self.pegadas:
                if pegada.id_lamina == nueva_lam.id_lamina:
                    esta_pegada = True
                    break
            
            if esta_pegada:
                self.repetidas.append(nueva_lam)
            else:
                self.pegadas.append(nueva_lam)

    def obtener_faltantes(self):
        faltantes = []
        for lam_cat in self.catalogo:
            esta_pegada = False
            for pegada in self.pegadas:
                if pegada.id_lamina == lam_cat.id_lamina:
                    esta_pegada = True
                    break
            
            if not esta_pegada:
                faltantes.append(lam_cat)
        
        # Función auxiliar para el ordenamiento
        def criterio_orden(lamina):
            if lamina.tipo == "Especial":
                prioridad_tipo = 1
            elif lamina.tipo == "Escudo":
                prioridad_tipo = 2
            else: # Normal
                prioridad_tipo = 3
                
            # Retorna una tupla: ordena primero por prioridad, y si hay empate, por id_lamina
            return (prioridad_tipo, lamina.id_lamina)
            
        faltantes.sort(key=criterio_orden)
        return faltantes


def simular_coleccion(album):
    sobres_totales = 0
    intercambios_totales = 0
    
    # Mientras la cantidad de láminas pegadas sea menor al total del catálogo
    while len(album.pegadas) < len(album.catalogo):
        faltantes = album.obtener_faltantes()
        intercambio_realizado = False
        
        for deseada in faltantes:
            # 1. Definir costo
            if deseada.tipo == "Normal":
                costo = 1
            elif deseada.tipo == "Escudo":
                costo = 2
            elif deseada.tipo == "Especial":
                costo = 4
                
            # 2. Revisar si nos alcanza
            if len(album.repetidas) >= costo:
                # 3. Pagar (sacando las últimas de la lista con pop)
                for _ in range(costo):
                    album.repetidas.pop()
                
                # 4. Pegar la nueva lámina
                nueva_pegada = Lamina(deseada.id_lamina, deseada.nombre, deseada.pais, deseada.tipo)
                album.pegadas.append(nueva_pegada)
                
                intercambio_realizado = True
                intercambios_totales += 1
                
                print(f"Intercambio exitoso: Conseguiste a {deseada.nombre} (Costo: {costo} repetidas).")
                
                # 5. Revisar bono de sobres (cada 5 totales)
                if intercambios_totales % 5 == 0:
                    print("Mi abuela me compro un sobre porque logre intercambiar varias laminas con mis amigos")
                    album.abrir_sobre()
                
                break # Rompemos el for para reevaluar la lista de faltantes actualizada
                
        # 6. Qué pasa si no pudimos hacer ningún intercambio (Sequía)
        if not intercambio_realizado:
            repetidas_iniciales = len(album.repetidas)
            
            # Comprar sobres hasta tener al menos una repetida nueva O completar el álbum de suerte
            while len(album.repetidas) == repetidas_iniciales and len(album.pegadas) < len(album.catalogo):
                album.abrir_sobre()
                sobres_totales += 1
                
            # Imprimimos solo una vez al salir de la sequía
            print(f"Abierto sobre para conseguir más repetidas. Sobres totales comprados: {sobres_totales}")

    print("¡ÁLBUM COMPLETADO!")


# --- BLOQUE DE PRUEBA Y CREACIÓN DEL ENTORNO ---
if __name__ == "__main__":
    # Fijamos una semilla para que los sobres entreguen siempre lo mismo al testear
    random.seed(42) 
    
    # 1. Crear un minicatálogo más grande (8 láminas) para lograr 5 intercambios
    catalogo_base = [
        Lamina(1, "Portada", "FIFA", "Especial"),
        Lamina(2, "Escudo Chile", "Chile", "Escudo"),
        Lamina(3, "Eduardo Vargas", "Chile", "Normal"),
        Lamina(4, "Ben Brereton", "Chile", "Normal"),
        Lamina(5, "Lionel Messi", "Argentina", "Especial"),
        Lamina(6, "Alexis Sánchez", "Chile", "Especial"),
        Lamina(7, "Gary Medel", "Chile", "Normal"),
        Lamina(8, "Gabriel Suazo", "Chile", "Normal")
    ]
    
    # 2. Generar el archivo mi_coleccion.txt con suficientes repetidas
    with open("mi_coleccion.txt", "w", encoding="utf-8") as f:
        f.write("3,Eduardo Vargas,Chile,Normal\n")
        f.write("4,Ben Brereton,Chile,Normal\n")
        # Inyectamos 15 repetidas de Vargas para asegurar que tenga saldo para comprar
        for _ in range(15):
            f.write("3,Eduardo Vargas,Chile,Normal\n")
        
    # 3. Ejecutar la simulación
    print("--- INICIANDO SIMULACIÓN ---")
    mi_album = Album(catalogo_base)
    mi_album.cargar_coleccion("mi_coleccion.txt")
    simular_coleccion(mi_album)