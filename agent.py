#!/usr/bin/env python3
import sys
import re
import ollama
from skill_loader import SkillLoader
from project_writer import ProjectWriter

MODELO = "qwen2.5-coder:3b"
_CACHE_SISTEMA = None

skill_loader = SkillLoader("skills")
project_writer = ProjectWriter("workspace")

def normalizar_formato_respuesta(respuesta):
    respuesta = re.sub(r'\[file:\s*', '[FILE: ', respuesta, flags=re.IGNORECASE)
    respuesta = re.sub(r'\[file\s+', '[FILE: ', respuesta, flags=re.IGNORECASE)
    respuesta = re.sub(r'\[\/file\]', '[/FILE]', respuesta, flags=re.IGNORECASE)
    respuesta = re.sub(r'\[FILE:\s+', '[FILE: ', respuesta)
    return respuesta

def extraer_archivos_manual(respuesta):
    patron = r'\[file:\s*([^\]]+)\](.*?)\[\/file\]'
    archivos = re.findall(patron, respuesta, re.DOTALL | re.IGNORECASE)
    
    if not archivos:
        patron_markdown = r'```(\w+)\n(.*?)```'
        bloques = re.findall(patron_markdown, respuesta, re.DOTALL)
        
        if bloques:
            extensiones = {
                'html': 'html', 'css': 'css', 'javascript': 'js',
                'python': 'py', 'js': 'js', 'json': 'json'
            }
            archivos_extraidos = []
            for i, (lenguaje, codigo) in enumerate(bloques):
                ext = extensiones.get(lenguaje.lower(), 'txt')
                nombre = f"archivo_{i+1}.{ext}"
                archivos_extraidos.append((nombre, codigo.strip()))
            return archivos_extraidos
    
    archivos_limpios = []
    for nombre, contenido in archivos:
        nombre = nombre.strip().replace(' ', '_')
        nombre = re.sub(r'[<>:"/\\|?*]', '', nombre)
        if not nombre:
            nombre = "archivo_sin_nombre.txt"
        archivos_limpios.append((nombre, contenido.strip()))
    
    return archivos_limpios

def construir_instruccion_sistema():
    global _CACHE_SISTEMA
    
    if _CACHE_SISTEMA is not None:
        return _CACHE_SISTEMA
    
    skills_content = skill_loader.load_all_skills()
    skills_part = f"Skills disponibles:\n{skills_content}" if skills_content else ""
    
    instruccion = f"""Eres un generador de código. Sigue estas reglas EXACTAS:

{skills_part}

FORMAT: Para cada archivo usa [FILE: nombre][contenido][/FILE]
- Solo el código dentro de estas etiquetas
- Sin explicaciones adicionales
- Múltiples archivos: múltiples etiquetas
- Código limpio y funcional

Genera el código ahora."""
    
    _CACHE_SISTEMA = instruccion
    return instruccion

def preguntar_al_agente(prompt_usuario):
    sistema = construir_instruccion_sistema()
    
    print("   Consultando al modelo...")
    
    try:
        response = ollama.chat(
            model=MODELO,
            messages=[
                {"role": "system", "content": sistema},
                {"role": "user", "content": prompt_usuario}
            ]
        )
        return response["message"]["content"]
    
    except Exception as e:
        return f"ERROR: No se pudo conectar con Ollama. ¿Está ejecutándose?\nDetalle: {e}"

def mostrar_ayuda():
    print("""
    COMANDOS:
    - 'salir', 'exit': Termina
    - 'help', '?': Muestra esta ayuda
    - 'modelo': Ve el modelo actual
    - 'skills': Ve skills cargados
    
    Ejemplo: "Crea una calculadora HTML+JS"
    """)

def guardar_archivos(respuesta, nombre_proyecto):
    import os
    
    respuesta_normalizada = normalizar_formato_respuesta(respuesta)
    archivos = project_writer.save_files_from_response(respuesta_normalizada, nombre_proyecto)
    
    if not archivos:
        archivos = extraer_archivos_manual(respuesta)
        if archivos:
            os.makedirs(f"workspace/{nombre_proyecto}", exist_ok=True)
            for nombre, contenido in archivos:
                ruta = f"workspace/{nombre_proyecto}/{nombre}"
                with open(ruta, 'w', encoding='utf-8') as f:
                    f.write(contenido)
    
    return archivos

def main():
    print("""
    ==========================================
         AGENTE LOCAL CON OLLAMA
         Genera codigo automaticamente
    ==========================================
    """)
    
    try:
        ollama.list()
        print(f"Conectado a Ollama")
        print(f"Modelo actual: {MODELO}")
    except Exception as e:
        print(f"Error: No se puede conectar a Ollama")
        print(f"   Asegurate de tener Ollama instalado y ejecutandose")
        print(f"   Descarga Ollama desde: https://ollama.ai")
        print(f"\nError: {e}")
        sys.exit(1)
    
    mostrar_ayuda()
    print("-" * 60)
    
    contador = 1
    
    while True:
        print(f"\n[{contador}] > ", end="")
        solicitud = input().strip()
        
        if solicitud.lower() in ['salir', 'exit', 'quit']:
            print("\nHasta luego")
            break
        
        if solicitud.lower() in ['help', '?']:
            mostrar_ayuda()
            continue
        
        if solicitud.lower() == 'modelo':
            print(f"Modelo actual: {MODELO}")
            print("   Para cambiarlo, edita la variable MODELO en agent.py")
            continue
        
        if solicitud.lower() == 'skills':
            skills = skill_loader.load_all_skills()
            if skills:
                print(f"Skills cargados ({len(skills)} caracteres)")
                print("   Los skills se estan usando en el prompt del sistema")
            else:
                print("No hay skills cargados. Crea archivos .md en la carpeta 'skills/'")
            continue
        
        if not solicitud:
            print("   Por favor escribe algo. Escribe 'help' para ver comandos.")
            continue
        
        print(f"\nProcesando: '{solicitud[:50]}...'")
        print("   Esto puede tomar unos segundos...\n")
        
        respuesta = preguntar_al_agente(solicitud)
        
        if respuesta.startswith("ERROR"):
            print(f"\n{respuesta}")
            continue
        
        print("\n" + "=" * 60)
        print("RESPUESTA DEL AGENTE:")
        print("=" * 60)
        print(respuesta)
        print("=" * 60)
        
        nombre_proyecto = f"peticion_{contador}_{solicitud[:30]}"
        archivos = guardar_archivos(respuesta, nombre_proyecto)
        
        if archivos:
            print(f"\nExito: Se generaron {len(archivos)} archivo(s)")
            print(f"Ubicacion: workspace/{nombre_proyecto}/")
        else:
            print(f"\nNo se encontraron archivos en la respuesta")
            print("   Asegurate de que el agente use el formato [FILE: ... ] [/FILE]")
        
        contador += 1

if __name__ == "__main__":
    main()