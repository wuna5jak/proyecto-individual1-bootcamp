# 🇬🇧 Project 07: Basic Sentiment & Frequency Analyzer for Reviews
 
> **Business goal:** Measure overall customer satisfaction from written reviews and find the most repeated keywords.
 
## 🎯 The task
 
Pure Python, **no libraries**:
 
1. **Normalize** the text: lowercase, remove `. , ! :` and split into words.
2. **Classify** each review as *Positive*, *Negative* or *Neutral/Mixed* using two reference word lists.
3. **Count** how many times each keyword appears across all reviews, using a dictionary.
**Tools:** `Python` · written in `VS Code` · run from the terminal
 
---
 
## 🛠️ What I built and why
 
### `stripping(text)`
Cleans **one review**. It removes the punctuation signs with `.replace()`, then `.strip().lower().split()` returns a **list of lowercase words**. Every other function reuses it.
 
### `clasificar_sentimientos(resena)`
Labels **one review**. It loops over the words with two flags, `en_la_lista_pos` and `en_la_lista_neg`.
 
- Both start as `False` ("nothing found yet") and turn `True` when a trigger word appears.
- After the loop:
  - only positive words → **Positiva**
  - only negative words → **Negativa**
  - both, or neither → **Neutra/Mixta**
- The decision is made **once per review**, after reading all its words.
- The task doesn't ask to count reviews, so the function only **returns the label**.
### `palabras_clave`
Joins both reference lists with `+` into a single list of keywords.
 
### `contar_palabras_clave(palabras_clave, resenas)`
Builds the **frequency dictionary** in two steps:
 
1. Collects all the words of all the reviews into **one flat list**.
   `.extend()` adds the words one by one, while `.append()` would create a list inside a list.
2. For each keyword, `.count()` returns how many times it appears, and `conteo[palabra_clave] = ...` stores it.
```python
conteo[palabra_clave] = palabras_sueltas.count(palabra_clave)
#  key = the word          value = how many times it appears
```
 
It returns the finished dictionary.
 
---
 
## ✅ Result
 
| Reviews | Label |
|:-------:|:------|
| 3 | **Positiva** |
| 3 | **Negativa** |
| 1 | **Neutra/Mixta** |
 
`rapido` and `lento` appear **twice**; every other keyword appears **once**.
 
## ⚠️ Limitations
 
- Matching is **exact**: `buen` ≠ `bueno`, so review 3 is classified *Negativa* only because of `caro`.
- Only four punctuation signs are removed.
---
 
## 💭 Self-reflection
 
- I would explore **more elegant solutions** than my function-by-function approach (for example `Counter` or dictionary comprehensions).
- I chose to go **old school**: a `.py` file launched from the terminal.
- I struggled with the **second exercise** because I misread it at first and thought I had to count words.
- I still struggle with **dictionaries**. I understand the idea of *key → value*, but I'm not yet confident connecting them or reading and writing data with Python syntax.
- **My method:** I build the logic in my head first, and when I can't express it in code, I turn to AI. I also use it to check whether something exists in Python (for example, *"can I remove several signs with `.replace()`?"*).
- I tend to think about the local problem **and** how the solution could be reused in future problems.
<br>
---
---
 
<br>
# 🇪🇸 Proyecto 07: Analizador básico de sentimiento y frecuencia en reseñas
 
> **Objetivo de negocio:** Medir la satisfacción general de los clientes a partir de reseñas escritas y detectar las palabras que más se repiten.
 
## 🎯 La tarea
 
Python puro, **sin librerías**:
 
1. **Normalizar** el texto: minúsculas, eliminar `. , ! :` y dividir en palabras.
2. **Clasificar** cada reseña como *Positiva*, *Negativa* o *Neutra/Mixta* usando dos listas de referencia.
3. **Contar** cuántas veces aparece cada palabra clave en todas las reseñas, usando un diccionario.
**Herramientas:** `Python` · escrito en `VS Code` · ejecutado desde la terminal
 
---
 
## 🛠️ Qué hice y por qué
 
### `stripping(text)`
Limpia **una reseña**. Elimina los signos de puntuación con `.replace()` y luego `.strip().lower().split()` devuelve una **lista de palabras en minúsculas**. Las demás funciones la reutilizan.
 
### `clasificar_sentimientos(resena)`
Etiqueta **una reseña**. Recorre las palabras con dos banderas, `en_la_lista_pos` y `en_la_lista_neg`.
 
- Ambas empiezan en `False` ("aún no he encontrado nada") y pasan a `True` cuando aparece una palabra clave.
- Al terminar el bucle:
  - solo positivas → **Positiva**
  - solo negativas → **Negativa**
  - ambas, o ninguna → **Neutra/Mixta**
- La decisión se toma **una vez por reseña**, después de leer todas sus palabras.
- La tarea no pide contar reseñas, así que la función solo **devuelve la etiqueta**.
### `palabras_clave`
Une las dos listas de referencia con `+` en una única lista de palabras clave.
 
### `contar_palabras_clave(palabras_clave, resenas)`
Construye el **diccionario de frecuencias** en dos pasos:
 
1. Reúne todas las palabras de todas las reseñas en **una lista plana**.
   `.extend()` añade las palabras una a una, mientras que `.append()` crearía una lista dentro de otra lista.
2. Para cada palabra clave, `.count()` devuelve cuántas veces aparece y `conteo[palabra_clave] = ...` lo guarda.
```python
conteo[palabra_clave] = palabras_sueltas.count(palabra_clave)
#  clave = la palabra       valor = cuántas veces aparece
```
 
Devuelve el diccionario terminado.
 
---
 
## ✅ Resultado
 
| Reseñas | Etiqueta |
|:-------:|:---------|
| 3 | **Positiva** |
| 3 | **Negativa** |
| 1 | **Neutra/Mixta** |
 
`rapido` y `lento` aparecen **dos veces**; el resto de palabras clave, **una**.
 
## ⚠️ Limitaciones
 
- La coincidencia es **exacta**: `buen` ≠ `bueno`, así que la reseña 3 sale *Negativa* solo por `caro`.
- Solo se eliminan cuatro signos de puntuación.
---
 
## 💭 Autorreflexión
 
- Exploraría **soluciones más elegantes** que mi enfoque función por función (por ejemplo `Counter` o diccionarios por comprensión).
- Elegí ir **a la antigua**: un archivo `.py` ejecutado desde la terminal.
- Me costó el **segundo ejercicio** porque lo entendí mal al principio y pensé que tenía que contar palabras.
- Los **diccionarios** todavía me cuestan. Entiendo la idea de *clave → valor*, pero aún no me siento segura conectándolos ni leyendo y escribiendo datos con la sintaxis de Python.
- **Mi método:** construyo primero la lógica en mi cabeza y, cuando no sé expresarla en código, recurro a la IA. También la uso para comprobar si algo existe en Python (por ejemplo, *"¿puedo quitar varios signos con `.replace()`?"*).
- Tiendo a pensar en el problema concreto **y** en cómo reutilizar la solución en problemas futuros.
