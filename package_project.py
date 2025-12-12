# package_project.py
import zipfile
import os
from datetime import datetime

def create_project_package():
    # Файлы для включения в архив
    files_to_include = [
        'main.py', 'config.py', 'data_loader.py', 'data_cleaner.py',
        'feature_engineer.py', 'analyzer.py', 'rfm_analyzer.py', 
        'visualizer.py', 'requirements.txt', 'README.md',
        'presentation.ipynb', 'generate_report.py','ecommerce-data.csv'
    ]
    
    # Создаем архив
    timestamp = datetime.now().strftime("%Y%m%d_%H%M")
    zip_filename = f"Анализ_клиентской_базы_{timestamp}.zip"
    
    with zipfile.ZipFile(zip_filename, 'w') as zipf:
        for file in files_to_include:
            if os.path.exists(file):
                zipf.write(file)
        
        # Добавляем папку results если есть
        if os.path.exists('results'):
            for root, dirs, files in os.walk('results'):
                for file in files:
                    zipf.write(os.path.join(root, file))
    
    print(f"📦 Проект упакован: {zip_filename}")
    return zip_filename

if __name__ == "__main__":
    create_project_package()