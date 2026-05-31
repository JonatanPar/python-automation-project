import datetime

# 1. Datos simulados que llegaron de un cliente (ej. reseñas de una app)
resenas = [
    "Me encanta esta aplicación, es excelente.",
    "El sistema se cae a cada rato, pésimo servicio.",
    "Es okay, pero le faltan funciones."
]

print("🤖 Iniciando procesamiento de automatización...")

# 2. Automatizar la creación de un reporte con la fecha de hoy
fecha_hoy = datetime.date.today()
nombre_archivo = f"reporte_{fecha_hoy}.txt"

with open(nombre_archivo, "w", encoding="utf-8") as archivo:
    archivo.write(f"--- REPORTE DE RESEÑAS ({fecha_hoy}) ---\n\n")
    
    for i, resena in enumerate(resenas, start=1):
        # Simulación de lógica de IA (Básica por ahora)
        if "encanta" in resena or "excelente" in resena:
            sentimiento = "POSITIVO 😊"
        elif "cae" in resena or "pesimo" in resena:
            sentimiento = "NEGATIVO 😡"
        else:
            sentimiento = "NEUTRO 😐"
            
        linea = f"Reseña #{i}: '{resena}' -> Sentimiento: {sentimiento}\n"
        archivo.write(linea)
        print(f"✅ Procesada reseña #{i}")

print(f"\n🎉 ¡Automatización completada! Reporte guardado como: {nombre_archivo}")