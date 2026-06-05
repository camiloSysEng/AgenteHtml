import re
import os
from pathlib import Path

class ProjectWriter:
    """Guarda los archivos generados por el agente en la carpeta workspace/"""
    
    def __init__(self, workspace_dir="workspace"):
        """
        Inicializa el escritor de proyectos
        
        Args:
            workspace_dir: Carpeta donde se guardaran los proyectos
        """
        self.workspace_dir = Path(workspace_dir)
        self.workspace_dir.mkdir(exist_ok=True)
        print(f"Workspace configurado en: {self.workspace_dir.absolute()}")
    
    def create_project_folder(self, project_name):
        """
        Crea una subcarpeta para un proyecto especifico
        
        Args:
            project_name: Nombre del proyecto
        
        Returns:
            Path: Ruta de la carpeta creada
        """
        # Limpiar el nombre del proyecto (quitar caracteres extranos)
        clean_name = re.sub(r'[^\w\-_\. ]', '_', project_name)
        clean_name = clean_name.replace(' ', '_')[:50]  # Maximo 50 caracteres
        
        project_path = self.workspace_dir / clean_name
        project_path.mkdir(exist_ok=True)
        return project_path
    
    def save_files_from_response(self, response_text, project_name="proyecto"):
        """
        Extrae archivos de la respuesta y los guarda en disco
        
        Busca archivos en formato:
        [FILE: nombre_archivo]
        contenido del archivo
        [/FILE]
        
        Args:
            response_text: Texto de respuesta del agente
            project_name: Nombre del proyecto
        
        Returns:
            list: Lista de rutas de archivos creados
        """
        files_created = []
        
        # Patron para encontrar bloques de archivos
        # Explicacion:
        # \[FILE:\s*([^\]]+)\]  -> busca [FILE: nombre]
        # (.*?)                 -> captura el contenido (non-greedy)
        # \[/FILE\]             -> busca [/FILE]
        pattern = r'\[FILE:\s*([^\]]+)\](.*?)\[/FILE\]'
        
        # Buscar todos los archivos en la respuesta
        matches = re.findall(pattern, response_text, re.DOTALL)
        
        if not matches:
            print("Advertencia: No se encontraron archivos en formato [FILE: ... ] [/FILE]")
            return files_created
        
        # Crear carpeta del proyecto
        project_folder = self.create_project_folder(project_name)
        
        print(f"\nExtrayendo {len(matches)} archivo(s)...")
        
        for filename, content in matches:
            # Limpiar nombre del archivo
            filename = filename.strip()
            # Eliminar caracteres problematicos
            filename = re.sub(r'[<>:"/\\|?*]', '_', filename)
            
            if not filename:
                print("   Advertencia: Se encontro un archivo sin nombre")
                continue
            
            # Ruta completa del archivo
            filepath = project_folder / filename
            
            # Crear subcarpetas si es necesario (ej: css/style.css)
            filepath.parent.mkdir(exist_ok=True)
            
            # Guardar el contenido
            try:
                with open(filepath, 'w', encoding='utf-8') as f:
                    f.write(content.strip())
                files_created.append(str(filepath))
                print(f"   Guardado: {filename}")
            except Exception as e:
                print(f"   Error al guardar {filename}: {e}")
        
        return files_created

# Para probar el archivo directamente
if __name__ == "__main__":
    writer = ProjectWriter()
    
    # Prueba con un ejemplo
    respuesta_prueba = '''
    [FILE: index.html]
    <!DOCTYPE html>
    <html>
    <head><title>Prueba</title></head>
    <body><h1>Hola Mundo</h1></body>
    </html>
    [/FILE]
    
    [FILE: style.css]
    body { background: blue; }
    [/FILE]
    '''
    
    archivos = writer.save_files_from_response(respuesta_prueba, "test_ejemplo")
    print(f"\nArchivos creados: {archivos}")