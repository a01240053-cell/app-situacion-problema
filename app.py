v


from datos import cargar

# ==============================================================
# TU BASE DE DATOS
# ==============================================================

ARCHIVO = "empleo_ingresos_juarez.csv"

filas = cargar(ARCHIVO)

# ==============================================================
# TU APP
# ==============================================================

nombre_app = "Empleo e ingresos en Juárez"

descripcion_app = "Compara los ingresos y el nivel de estudios de las personas que trabajan en Juárez, Chihuahua y Monterrey."

persona = "Estudiante universitario"

quien_es = "Estudiante próximo a graduarse que busca oportunidades laborales en diferentes ciudades."

decision = "Decidir en qué ciudad le conviene buscar empleo."

# ==============================================================
# ¿En qué ciudad se obtiene el mayor ingreso promedio?
# ==============================================================

pregunta_1 = "¿En qué ciudad se obtiene el mayor ingreso promedio?"

# ---------- Funciones auxiliares ----------

ciudades = ["Juárez", "Chihuahua", "Monterrey"]

def promedio_ciudad(ciudad):
    total = 0
    cantidad = 0

    for fila in filas:
        if fila["ciudad"] == ciudad:
            if fila["ingreso_mensual"] is not None:
                total = total + fila["ingreso_mensual"]
                cantidad = cantidad + 1

    if cantidad > 0:
        return total / cantidad

    return None

# ---------- Respuesta ----------

def calcular_respuesta_1():
    mejor_ciudad = ""
    mayor_ingreso = -1

    for ciudad in ciudades:
        promedio = promedio_ciudad(ciudad)

        if promedio is not None:
            if promedio > mayor_ingreso:
                mayor_ingreso = promedio
                mejor_ciudad = ciudad

    if mejor_ciudad == "":
        return "No hay datos de ingresos disponibles."

    return f"{mejor_ciudad}, con un ingreso promedio mensual de ${mayor_ingreso:,.2f} MXN."

respuesta_1 = calcular_respuesta_1()

# ---------- Gráfica ----------

titulo_grafica_1 = "Ingreso mensual promedio por ciudad (MXN)"

opciones_grafica_1 = []

for ciudad in ciudades:
    if promedio_ciudad(ciudad) is not None:
        opciones_grafica_1.append(ciudad)

def calcular_valores_grafica_1(opciones):
    valores = []

    for opcion in opciones:
        valor = promedio_ciudad(opcion)
        valores.append(round(valor, 2))

    return valores

valores_grafica_1 = calcular_valores_grafica_1(opciones_grafica_1)

# ---------- Cómo se calculó ----------

pasos_1 = [
    "Se separaron los registros por ciudad.",
    "Se sumaron los ingresos mensuales disponibles.",
    "Se dividió la suma entre la cantidad de personas con ingreso registrado.",
    "Se compararon los promedios para identificar la ciudad con mayor ingreso."
]

# ==============================================================
# ¿Qué nivel de estudios tiene el mayor ingreso promedio?
# ==============================================================

pregunta_2 = "¿Qué nivel de estudios tiene el mayor ingreso promedio?"

# ---------- Funciones auxiliares ----------

niveles = []

for fila in filas:
    nivel = fila["nivel_escolar"]

    if nivel is not None and nivel != "":
        if nivel not in niveles:
            niveles.append(nivel)

def promedio_nivel(nivel):
    total = 0
    cantidad = 0

    for fila in filas:
        if fila["nivel_escolar"] == nivel:
            if fila["ingreso_mensual"] is not None:
                total = total + fila["ingreso_mensual"]
                cantidad = cantidad + 1

    if cantidad > 0:
        return total / cantidad

    return None

# ---------- Respuesta ----------

def calcular_respuesta_2():
    mejor_nivel = ""
    mayor_ingreso = -1

    for nivel in niveles:
        promedio = promedio_nivel(nivel)

        if promedio is not None:
            if promedio > mayor_ingreso:
                mayor_ingreso = promedio
                mejor_nivel = nivel

    if mejor_nivel == "":
        return "No hay datos de ingresos disponibles."

    return f"{mejor_nivel}, con un ingreso promedio mensual de ${mayor_ingreso:,.2f} MXN."

respuesta_2 = calcular_respuesta_2()

# ---------- Gráfica ----------

titulo_grafica_2 = "Ingreso mensual promedio por nivel de estudios (MXN)"

opciones_grafica_2 = []

for nivel in niveles:
    if promedio_nivel(nivel) is not None:
        opciones_grafica_2.append(nivel)

def calcular_valores_grafica_2(opciones):
    valores = []

    for opcion in opciones:
        valor = promedio_nivel(opcion)
        valores.append(round(valor, 2))

    return valores

valores_grafica_2 = calcular_valores_grafica_2(opciones_grafica_2)

# ---------- Cómo se calculó ----------

pasos_2 = [
    "Se identificaron los diferentes niveles de estudios.",
    "Se sumaron los ingresos disponibles de cada nivel escolar.",
    "Se calculó el ingreso promedio de cada nivel.",
    "Se compararon los resultados para identificar el nivel con mayor ingreso."
]

# ==============================================================
# ¿Cuántas personas con estudios universitarios tienen trabajo en cada ciudad?
# ==============================================================

pregunta_3 = "¿Cuántas personas con estudios universitarios tienen trabajo en cada ciudad?"

# ---------- Funciones auxiliares ----------

def contar_universitarios(ciudad):
    cantidad = 0

    for fila in filas:
        if fila["ciudad"] == ciudad:
            nivel = fila["nivel_escolar"]

            if nivel is not None:
                nivel = nivel.lower()

                if nivel in ["licenciatura", "profesional", "universidad", "universitario", "maestría", "doctorado"]:
                    cantidad = cantidad + 1

    return cantidad

# ---------- Respuesta ----------

def calcular_respuesta_3():
    juarez = contar_universitarios("Juárez")
    chihuahua = contar_universitarios("Chihuahua")
    monterrey = contar_universitarios("Monterrey")

    return f"Juárez: {juarez} personas; Chihuahua: {chihuahua} personas; Monterrey: {monterrey} personas."

respuesta_3 = calcular_respuesta_3()

# ---------- Gráfica ----------

titulo_grafica_3 = "Personas encuestadas con estudios universitarios por ciudad"

opciones_grafica_3 = ciudades

def calcular_valores_grafica_3(opciones):
    valores = []

    for opcion in opciones:
        valor = contar_universitarios(opcion)
        valores.append(valor)

    return valores

valores_grafica_3 = calcular_valores_grafica_3(opciones_grafica_3)

# ---------- Cómo se calculó ----------

pasos_3 = [
    "Se identificaron las personas con estudios universitarios y de posgrado.",
    "Se clasificaron los registros según su ciudad.",
    "Se contó la cantidad de personas que cumplen con estas características.",
    "Se compararon las cantidades registradas en las tres ciudades."
]

