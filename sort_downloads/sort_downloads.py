import os
import shutil
from pathlib import Path

# Словарь соответствия расширений -> папки назначения
EXTENSION_MAP = {
    # Изображения
    '.jpg': 'Images', '.jpeg': 'Images', '.png': 'Images',
    '.gif': 'Images', '.bmp': 'Images', '.svg': 'Images',
    # Документы
    '.pdf': 'Documents', '.docx': 'Documents', '.doc': 'Documents',
    '.txt': 'Documents', '.xlsx': 'Documents', '.pptx': 'Documents',
    # Архивы
    '.zip': 'Archives', '.rar': 'Archives', '.7z': 'Archives',
    '.tar': 'Archives', '.gz': 'Archives'
}

def get_downloads_path():
    """Возвращает путь к папке 'Загрузки' для текущей ОС."""
    home = Path.home()
    # Стандартные имена папки загрузок
    downloads_candidates = [
        home / 'Downloads',
        home / 'Загрузки',
        home / 'Descargas',
        home / 'Téléchargements'
    ]
    for candidate in downloads_candidates:
        if candidate.exists() and candidate.is_dir():
            return candidate
    # Если ничего не найдено, используем ~/Downloads (или текущую папку)
    return home / 'Downloads'

def ensure_dir(path):
    """Создаёт папку, если её нет."""
    path.mkdir(parents=True, exist_ok=True)

def get_unique_filename(dest_dir, filename):
    """Возвращает уникальное имя файла, если файл с таким именем уже существует."""
    dest_path = dest_dir / filename
    if not dest_path.exists():
        return filename
    stem = dest_path.stem
    suffix = dest_path.suffix
    counter = 1
    while True:
        new_name = f"{stem}_{counter}{suffix}"
        new_path = dest_dir / new_name
        if not new_path.exists():
            return new_name
        counter += 1

def sort_downloads(downloads_path=None):
    """
    Основная функция сортировки.
    Если путь не указан, определяется автоматически.
    """
    if downloads_path is None:
        downloads_path = get_downloads_path()
    downloads_path = Path(downloads_path)

    if not downloads_path.exists():
        print(f"Папка '{downloads_path}' не найдена.")
        return

    print(f"Сортировка файлов в: {downloads_path}")

    # Собираем все файлы (не каталоги) из папки загрузок
    files = [f for f in downloads_path.iterdir() if f.is_file()]

    if not files:
        print("В папке загрузок нет файлов для сортировки.")
        return

    # Группируем файлы по расширениям
    for file_path in files:
        extension = file_path.suffix.lower()
        # Определяем папку назначения (если расширение не в словаре -> 'Other')
        dest_folder_name = EXTENSION_MAP.get(extension, 'Other')
        dest_dir = downloads_path / dest_folder_name

        # Создаём папку, если нужно
        ensure_dir(dest_dir)

        # Получаем уникальное имя файла, чтобы не перезаписывать существующие
        new_filename = get_unique_filename(dest_dir, file_path.name)
        dest_path = dest_dir / new_filename

        # Перемещаем файл
        shutil.move(str(file_path), str(dest_path))
        print(f"Перемещён: {file_path.name} -> {dest_folder_name}/{new_filename}")

    print("Сортировка завершена!")

if __name__ == "__main__":
    # Можно передать свой путь, например: sort_downloads(Path('/путь/к/папке'))
    sort_downloads()