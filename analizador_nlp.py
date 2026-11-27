
palabras_positivas = ["excelente", "rapido", "bueno", "genial", "recomiendo",
"perfecto", "amable"]
palabras_negativas = ["lento", "malo", "pesimo", "roto", "caro", "demora", "horrible"]
resenas = [
"El envio fue super rapido y el producto llego perfecto!",
"Pesimo servicio, el paquete llego roto y con mucha demora.",
"Buen producto, aunque un poco caro para lo que ofrece.",
"Excelente atencion, el personal fue muy amable. Lo recomiendo!",
"Horrible experiencia: lento, malo y nadie responde.",
"El producto es bueno y rapido de instalar, pero el soporte es lento.",
"Todo genial, volveria a comprar sin dudarlo."
]

def stripping(text):
    signos = [".", ",", "!", ":"]
    for signo in signos:
        if signo in text:
            text = text.replace(signo, "")
    return text.strip().lower().split()


#palabras_sueltas = []   #we will need this one later
#for resena in resenas:
    #palabras_sueltas.extend(stripping(resena))

#print(palabras_sueltas)

#.append() adds the whole list as one item (and we will get a list inside a list)
#.extend() adds each word individually

def clasificar_sentimientos(resena):
    palabras = stripping(resena)

    en_la_lista_pos = False
    en_la_lista_neg = False

    for palabra in palabras:
        if palabra in palabras_positivas:
            en_la_lista_pos = True
        if palabra in palabras_negativas:
            en_la_lista_neg = True

    if en_la_lista_pos and not en_la_lista_neg:
        return "Positiva"
    elif en_la_lista_neg and not en_la_lista_pos:
        return "Negativa"
    else:
        return "Neutra/Mixta"

#print(clasificar_sentimientos("El producto es bueno y rapido de instalar, pero el soporte es lento."))
#print(clasificar_sentimientos("Pesimo servicio, el paquete llego roto y con mucha demora."))
#print(clasificar_sentimientos("Todo genial, volveria a comprar sin dudarlo."))

#como no dice contar las reseñas, no he creado las listas [] para meterlas, solamente las etiqueto

palabras_clave = palabras_positivas + palabras_negativas

def contar_palabras_clave(palabras_clave, resenas): 
    palabras_sueltas = []  
    for resena in resenas:
        palabras_sueltas.extend(stripping(resena))
   
    conteo = {}
    for palabra_clave in palabras_clave:
       conteo[palabra_clave] = palabras_sueltas.count(palabra_clave)
    return conteo

#print(contar_palabras_clave(palabras_clave, resenas))