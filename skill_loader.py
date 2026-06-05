import os
from pathlib import Path

class SkillLoader:
    """Carga habilidades (skills) desde archivos Markdown en la carpeta skills/"""
    
    def __init__(self, skills_dir="skills"):
        """
        Inicializa el cargador de skills
        
        Args:
            skills_dir: Nombre de la carpeta donde estan los archivos .md
        """
        self.skills_dir = Path(skills_dir)
    
    def load_skill_from_file(self, filepath):
        """
        Lee un archivo .md y devuelve su contenido
        
        Args:
            filepath: Ruta del archivo a leer
        
        Returns:
            str: Contenido del archivo o mensaje de error
        """
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                return f.read()
        except FileNotFoundError:
            return f"Error: No se encontro el archivo {filepath}"
        except Exception as e:
            return f"Error al leer {filepath}: {e}"
    
    def load_all_skills(self):
        """
        Recorre todos los archivos .md en la carpeta skills/ y los combina
        
        Returns:
            str: Todo el contenido de todos los skills concatenado
        """
        skills_content = []
        
        # Verificar si la carpeta existe
        if not self.skills_dir.exists():
            print(f"Advertencia: La carpeta '{self.skills_dir}' no existe")
            print(f"Creandola automaticamente...")
            self.skills_dir.mkdir(exist_ok=True)
            return ""
        
        # Buscar todos los archivos .md
        archivos_md = list(self.skills_dir.glob("*.md"))
        
        if not archivos_md:
            print(f"Advertencia: No se encontraron archivos .md en la carpeta '{self.skills_dir}'")
            return ""
        
        print(f"Cargando {len(archivos_md)} skills...")
        
        for md_file in archivos_md:
            content = self.load_skill_from_file(md_file)
            if content and not content.startswith("Error"):
                # Agregar un titulo con el nombre del skill
                skills_content.append(f"\n## SKILL: {md_file.stem}\n{content}\n")
                print(f"   Cargado: {md_file.name}")
            else:
                print(f"   Error: {md_file.name}")
        
        return "\n".join(skills_content)

# Para probar el archivo directamente
if __name__ == "__main__":
    loader = SkillLoader()
    print("=== PRUEBA DE SKILL_LOADER ===\n")
    todos_los_skills = loader.load_all_skills()
    print(f"\nTotal de caracteres cargados: {len(todos_los_skills)}")
    print("\nPrimeros 500 caracteres:")
    print(todos_los_skills[:500])