#!/usr/bin/env python3
"""
Script para verificar que el proyecto esté listo para despliegue en Render
"""

import os
import sys

def check_file_exists(filename, description):
    """Verificar si un archivo existe"""
    if os.path.exists(filename):
        print(f"✅ {filename} - {description}")
        return True
    else:
        print(f"❌ {filename} - {description} - FALTANTE")
        return False

def check_requirements():
    """Verificar archivo requirements.txt"""
    if not check_file_exists("requirements.txt", "Dependencias de Python"):
        return False
    
    with open("requirements.txt", "r") as f:
        content = f.read()
        required_packages = [
            "fastapi",
            "uvicorn",
            "supabase",
            "requests",
            "python-dotenv",
            "pydantic",
            "jinja2"
        ]
        
        missing_packages = []
        for package in required_packages:
            if package not in content:
                missing_packages.append(package)
        
        if missing_packages:
            print(f"❌ Paquetes faltantes en requirements.txt: {', '.join(missing_packages)}")
            return False
        else:
            print("✅ Todos los paquetes requeridos están en requirements.txt")
            return True

def check_main_files():
    """Verificar archivos principales"""
    files_to_check = [
        ("main.py", "Aplicación principal FastAPI"),
        ("database.py", "Gestión de base de datos"),
        ("models.py", "Modelos Pydantic"),
        ("data_loader.py", "Cargador de datos"),
        ("start.py", "Script de inicio para Render"),
        ("render.yaml", "Configuración de Render"),
        ("Procfile", "Configuración alternativa para Render"),
        ("runtime.txt", "Versión de Python"),
        (".gitignore", "Archivos a ignorar en Git")
    ]
    
    all_exist = True
    for filename, description in files_to_check:
        if not check_file_exists(filename, description):
            all_exist = False
    
    return all_exist

def check_templates():
    """Verificar templates HTML"""
    templates_dir = "templates"
    if not os.path.exists(templates_dir):
        print(f"❌ Directorio {templates_dir} no existe")
        return False
    
    required_templates = [
        "base.html",
        "index.html", 
        "tenders.html",
        "tender_detail.html",
        "products.html",
        "sync.html",
        "error.html"
    ]
    
    all_exist = True
    for template in required_templates:
        template_path = os.path.join(templates_dir, template)
        if not check_file_exists(template_path, f"Template {template}"):
            all_exist = False
    
    return all_exist

def check_sql_files():
    """Verificar archivos SQL"""
    sql_files = [
        ("database_setup.sql", "Script SQL inicial"),
        ("database_setup_v2.sql", "Script SQL actualizado")
    ]
    
    all_exist = True
    for filename, description in sql_files:
        if not check_file_exists(filename, description):
            all_exist = False
    
    return all_exist

def main():
    """Función principal de verificación"""
    print("🔍 Verificando preparación para despliegue en Render...\n")
    
    checks = [
        ("Archivos principales", check_main_files),
        ("Dependencias", check_requirements),
        ("Templates HTML", check_templates),
        ("Scripts SQL", check_sql_files)
    ]
    
    all_passed = True
    for check_name, check_func in checks:
        print(f"\n📋 {check_name}:")
        if not check_func():
            all_passed = False
    
    print("\n" + "="*50)
    if all_passed:
        print("🎉 ¡Todo está listo para el despliegue!")
        print("\n📝 Próximos pasos:")
        print("1. Sube el código a GitHub/GitLab")
        print("2. Crea un proyecto en Supabase")
        print("3. Ejecuta database_setup_v2.sql en Supabase")
        print("4. Crea un servicio web en Render")
        print("5. Configura las variables de entorno SUPABASE_URL y SUPABASE_KEY")
        print("6. ¡Despliega!")
    else:
        print("❌ Hay problemas que necesitan ser resueltos antes del despliegue")
        sys.exit(1)

if __name__ == "__main__":
    main()
