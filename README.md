#Project 07: Basic Sentiment & Frequency Analyzer for Reviews

##Business goal: Measure overall customer satisfaction from written reviews and find the most repeated keywords.

##Task (pure Python, no libraries):

 - Normalize the text: lowercase, remove . , ! : and split into words.
 - Label each review as Positive, Negative or Neutral/Mixed using two reference word lists.
 - Build a dictionary with how many times each keyword appears across all reviews.

Tools: Written in VS Code as a .py file and run from the terminal.

##What I built and why
stripping(text) cleans one review. It removes the punctuation signs with .replace(), then .strip().lower().split() returns a list of lowercase words. Every other function reuses it.
clasificar_sentimientos(resena) labels one review. It loops over the words with two flags, en_la_lista_pos and en_la_lista_neg. Both start as False ("nothing found yet") and turn True when a trigger word appears. After the loop: only positive words means Positiva, only negative words means Negativa, and both or neither means Neutra/Mixta. The decision is made once per review, after reading all its words. The task doesn't ask to count reviews, so the function only returns the label.
palabras_clave joins both reference lists with +.
contar_palabras_clave(palabras_clave, resenas) builds the frequency dictionary in two steps. First it collects all words of all reviews into one flat list (.extend() adds words one by one, while .append() would create a list inside a list). Then, for each keyword, .count() returns how many times it appears, and conteo[palabra_clave] = ... stores it (key = word, value = count). It returns the dictionary.

Result: 3 positive, 3 negative and 1 mixed review. "rapido" and "lento" appear twice, every other keyword once.

Limitations: Matching is exact ("buen" ≠ "bueno", so review 3 is classified Negative because of "caro"), and only four punctuation signs are removed.

###Self-reflection
I would explore more elegant solutions than my function-by-function approach (for example Counter or dictionary comprehensions).
I chose to go "old school": a .py file launched from the terminal.
I struggled with the second exercise because I misread it at first and thought I had to count words.
I still struggle with dictionaries. I understand the idea of key → value, but I'm not yet confident connecting them or reading and writing data with Python syntax.
My method: I build the logic in my head first, and when I can't express it in code, I turn to AI. I also use it to check whether something exists in Python (for example, "can I remove several signs with .replace()?").
I tend to think about the local problem and also how the solution could be reused in future problems.


#Proyecto 07: Analizador básico de sentimiento y frecuencia en reseñas

##Objetivo de negocio: Medir la satisfacción general de los clientes a partir de reseñas escritas y detectar las palabras que más se repiten.

##Tarea (Python puro, sin librerías):

- Normalizar el texto: minúsculas, eliminar . , ! : y dividir en palabras.
- Etiquetar cada reseña como Positiva, Negativa o Neutra/Mixta usando dos listas de referencia.
- Construir un diccionario con cuántas veces aparece cada palabra clave en todas las reseñas.

##Herramientas: Escrito en VS Code como archivo .py y ejecutado desde la terminal.

##Qué hice y por qué
stripping(text) limpia una reseña. Elimina los signos con .replace() y luego .strip().lower().split() devuelve una lista de palabras en minúsculas. Las demás funciones la reutilizan.
clasificar_sentimientos(resena) etiqueta una reseña. Recorre las palabras con dos banderas, en_la_lista_pos y en_la_lista_neg. Ambas empiezan en False ("aún no he encontrado nada") y pasan a True cuando aparece una palabra clave. Al terminar: solo positivas es Positiva, solo negativas es Negativa, y ambas o ninguna es Neutra/Mixta. La decisión se toma una vez por reseña, después de leer todas sus palabras. La tarea no pide contar reseñas, así que la función solo devuelve la etiqueta.
palabras_clave une las dos listas de referencia con +.
contar_palabras_clave(palabras_clave, resenas) construye el diccionario de frecuencias en dos pasos. Primero reúne todas las palabras de todas las reseñas en una lista plana (.extend() añade las palabras una a una, mientras que .append() crearía una lista dentro de otra lista). Después, para cada palabra clave, .count() devuelve cuántas veces aparece y conteo[palabra_clave] = ... lo guarda (clave = palabra, valor = cantidad). Devuelve el diccionario.

Resultado: 3 reseñas positivas, 3 negativas y 1 mixta. "rapido" y "lento" aparecen dos veces, el resto una.

Limitaciones: La coincidencia es exacta ("buen" ≠ "bueno", por eso la reseña 3 sale Negativa por "caro") y solo se eliminan cuatro signos de puntuación.

###Autorreflexión
Exploraría soluciones más elegantes que mi enfoque función por función (por ejemplo Counter o diccionarios por comprensión).
Elegí ir "a la antigua": un archivo .py ejecutado desde la terminal.
Me costó el segundo ejercicio porque lo entendí mal al principio y pensé que tenía que contar palabras.
Los diccionarios todavía me cuestan. Entiendo la idea de clave → valor, pero aún no me siento segura conectándolos ni leyendo y escribiendo datos con la sintaxis de Python.
Mi método: construyo primero la lógica en mi cabeza y, cuando no sé expresarla en código, recurro a la IA. También la uso para comprobar si algo existe en Python (por ejemplo, "¿puedo quitar varios signos con .replace()?").
Tiendo a pensar en el problema concreto y también en cómo reutilizar la solución en problemas futuros.