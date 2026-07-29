## Introducción

El Mundial de Norteamérica 2026 está a la vuelta de la esquina y la fiebre por el álbum de láminas ha comenzado. En una realidad alternativa, la selección chilena logró una clasificación histórica utilizando su nómina del año 2025, sumando así un total de 49 equipos en la máxima cita planetaria (finalmente sonrie la esferica).

Como buen fanático, ya conseguiste el álbum y tienes un archivo de texto con todas las láminas que te han salido hasta ahora. Sin embargo, te diste cuenta de que tienes muchísimas láminas repetidas y el tiempo apremia. Para completar el álbum de la forma más eficiente posible, has decidido aplicar tus conocimientos de programación para crear un simulador del "Mercado de Intercambios" y de apertura de sobres. ¡Es hora de codificar tu camino hacia el álbum completo!

## Objetivo

Deberás modelar el sistema del álbum y las láminas utilizando Programación Orientada a Objetos (OOP). Por otro lado, tu programa debe leer un archivo de texto con tu colección actual, identificar qué láminas te faltan y ejecutar una simulación de intercambios con otros coleccionistas.

Para esto, debes implementar las siguientes clases y funciones:

### 1. Clase `Lamina`
Representa una lámina individual del álbum.
*   **Atributos:**
    *   `id_lamina` (int): Número único de la lámina.
    *   `nombre` (str): Nombre del jugador o elemento.
    *   `pais` (str): País al que pertenece.
    *   `tipo` (str): Puede ser `"Normal"`, `"Escudo"`, o `"Especial"`. (Las especiales son la portada y jugadores históricos).

### 2. Clase `Album`
Representa tu álbum y tu mazo de láminas repetidas.
*   **Atributos:**
    *   `catalogo` (list): Lista que contiene **todas** las instancias de `Lamina` que existen en el mundial.
    *   `pegadas` (list): Lista con las instancias de `Lamina` que ya están en tu álbum (no debe contener duplicados).
    *   `repetidas` (list): Lista con las instancias de `Lamina` que tienes duplicadas y usarás como moneda de cambio.
*   **Métodos:**
    *   `cargar_coleccion(self, ruta_archivo)`: 
        *   **Input:** `ruta_archivo` (str) con el nombre del archivo `.txt` a leer.
        *   **Output:** Ninguno.
        *   **Descripción:** Lee el archivo indicado (donde cada línea tiene el formato `ID,Nombre,Pais,Tipo`). Por cada línea, instancia un objeto `Lamina`. Si la lámina ya se encuentra en la lista `pegadas` (comparando por el `id_lamina`), debe agregarse a la lista `repetidas`; si no, se agrega a `pegadas`.
    *   `abrir_sobre(self)`: 
        *   **Input:** Ninguno.
        *   **Output:** Ninguno.
        *   **Descripción:** Selecciona aleatoriamente 5 láminas desde la lista `catalogo`. Para cada una, revisa si ya la tienes en `pegadas` **(comparando por el `id_lamina`)**. Si es así, la envía a `repetidas`; si no, la agrega a `pegadas`.
    *   `obtener_faltantes(self)`:
        *   **Input:** Ninguno.
        *   **Output:** `list` de objetos `Lamina`.
        *   **Descripción:** Compara el `catalogo` con tus láminas `pegadas` y retorna una lista con las láminas que te faltan para completar el álbum. **Importante:** Esta lista debe estar ordenada por prioridad de intercambio: primero `"Especial"`, luego `"Escudo"` y finalmente `"Normal"`. **En caso de empate en el tipo, debes ordenarlas de menor a mayor según su `id_lamina`.**

### 3. Función `simular_coleccion(album)`
Esta función corre fuera de las clases y maneja la lógica del mercado.
*   **Input:** `album` (Instancia de la clase `Album`).
*   **Output:** Ninguno. La función debe imprimir en pantalla los eventos importantes.
*   **Descripción:** Mediante un ciclo, la función debe intentar conseguir las láminas faltantes usando las `repetidas` como moneda de cambio, hasta que el álbum esté completo, bajo las siguientes reglas:
    1.  **Tasas de cambio:** 
        *   1 lámina faltante `"Normal"` cuesta **1 lámina repetida** (cualquiera).
        *   1 lámina faltante `"Escudo"` cuesta **2 láminas repetidas**.
        *   1 lámina faltante `"Especial"` cuesta **4 láminas repetidas**.
    2.  Debes intentar cambiar siempre respetando la prioridad de la lista obtenida. Al realizar un cambio, las láminas repetidas usadas deben eliminarse de tu lista **(saca siempre las últimas láminas agregadas a la lista `repetidas`)**.
    3.  **Bono de sobres:** Por cada 5 intercambios exitosos **en total** que logres hacer (no importa si compraste sobres por sequía entremedio), te regalan un sobre.
    4.  **Sequía de repetidas:** Si te quedas sin suficientes láminas repetidas para hacer intercambios, debes comprar sobres (`abrir_sobre()`) uno tras otro hasta que obtengas al menos **una lámina repetida nueva** que te permita volver al mercado.
    
*   **Impresiones en pantalla (Plantillas obligatorias):** Para asegurar que tu output sea correcto y evaluable, debes utilizar exactamente los siguientes formatos de impresión:
    *   Cada vez que realices un intercambio exitoso: 
        `print(f"Intercambio exitoso: Conseguiste a {nombre_lamina} (Costo: {costo} repetidas).")`
    *   Cada vez que recibas el bono de sobres (cada 5 intercambios exitosos en total):
        `print("Mi abuela me compro un sobre porque logre intercambiar varias laminas con mis amigos")`
    *   Al comprar sobres por quedarte sin repetidas suficientes (imprime esto *una vez* al salir de la sequía, mostrando el total acumulado de sobres comprados hasta el momento): 
        `print(f"Abierto sobre para conseguir más repetidas. Sobres totales comprados: {sobres_totales}")`
    *   Al completar el álbum: 
        `print("¡ÁLBUM COMPLETADO!")`

## Ejemplo

*Nota: Para manejar la aleatoriedad de los sobres y se pueda evaluar de forma determinista, los evaluadores inyectarán una "semilla" (seed) a la librería random. Tu programa solo debe preocuparse de llamar a las funciones de aleatoriedad correctamente.*

Para este ejemplo, el código asumirá un minicatálogo base de solo 5 láminas en total para simplificar:
* ID 1: Portada, FIFA, Especial
* ID 2: Escudo Chile, Chile, Escudo
* ID 3: Eduardo Vargas, Chile, Normal
* ID 4: Ben Brereton, Chile, Normal
* ID 5: Lionel Messi, Argentina, Especial
* ID 6: Alexis Sánchez, Chile, Especial
* ID 7: Gary Medel, Chile, Normal
* ID 8: Gabriel Suazo, Chile, Normal

Tu programa recibirá un archivo `.txt` con tu colección inicial.

#### Input (`mi_coleccion.txt`)
```text
3,Eduardo Vargas,Chile,Normal
4,Ben Brereton,Chile,Normal
3,Eduardo Vargas,Chile,Normal
3,Eduardo Vargas,Chile,Normal
3,Eduardo Vargas,Chile,Normal
3,Eduardo Vargas,Chile,Normal
3,Eduardo Vargas,Chile,Normal
3,Eduardo Vargas,Chile,Normal
3,Eduardo Vargas,Chile,Normal
3,Eduardo Vargas,Chile,Normal
3,Eduardo Vargas,Chile,Normal
3,Eduardo Vargas,Chile,Normal
3,Eduardo Vargas,Chile,Normal
3,Eduardo Vargas,Chile,Normal
3,Eduardo Vargas,Chile,Normal
3,Eduardo Vargas,Chile,Normal
3,Eduardo Vargas,Chile,Normal
```

#### Output
```
--- INICIANDO SIMULACIÓN ---
Intercambio exitoso: Conseguiste a Portada (Costo: 4 repetidas).
Intercambio exitoso: Conseguiste a Lionel Messi (Costo: 4 repetidas).
Intercambio exitoso: Conseguiste a Alexis Sánchez (Costo: 4 repetidas).
Intercambio exitoso: Conseguiste a Escudo Chile (Costo: 2 repetidas).
Intercambio exitoso: Conseguiste a Gary Medel (Costo: 1 repetidas).
Mi abuela me compro un sobre porque logre intercambiar varias laminas con mis amigos
Intercambio exitoso: Conseguiste a Gabriel Suazo (Costo: 1 repetidas).
¡ÁLBUM COMPLETADO!
```

**Explicación:** 

Al iniciar, el archivo te otorga a Eduardo Vargas y Ben Brereton en tu álbum, y te deja con 15 láminas repetidas en tu mazo. Al entrar a la simulación, el programa ordena las 6 láminas que te faltan respetando estrictamente la prioridad y el orden de los IDs.

Las primeras tres de la lista son las Especiales (Portada, Messi y Alexis Sánchez). Como cuestan 4 repetidas cada una y tú tienes 15, el programa las intercambia una tras otra. Gastas 12 repetidas en total y te quedan 3.

Luego, el programa evalúa la prioridad Escudo y compra el Escudo de Chile gastando 2 repetidas. Te queda 1 sola repetida en el mazo.

A continuación, pasa a evaluar las láminas Normales. La primera faltante es Gary Medel. La compras gastando tu última repetida, quedando tu mazo en 0.

¡En este punto exacto lograste tu 5º intercambio exitoso! Esto gatilla el evento especial: se imprime el mensaje de la abuelita y recibes un sobre de regalo.

Las láminas aleatorias de ese sobre entran a tu sistema. Como ya tienes casi todo el álbum, te salen repetidas, recargando tu mazo.

En la siguiente vuelta del ciclo, el programa detecta que solo te falta 1 lámina: Gabriel Suazo. Como ahora tienes repetidas nuevas gracias al sobre, pagas 1 de ellas, pegas a Suazo y completas el álbum.