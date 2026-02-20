from pathlib import Path
import shutil


def get_unique_target_path(target_dir: Path, filename: str) -> Path:
    """Возвращает уникальный путь в target_dir, добавляя суффиксы _1, _2, ... при конфликте."""
    base_path = target_dir / filename
    if not base_path.exists():
        return base_path

    stem = base_path.stem
    suffix = base_path.suffix
    counter = 1

    while True:
        candidate = target_dir / f"{stem}_{counter}{suffix}"
        if not candidate.exists():
            return candidate
        counter += 1


def move_file_safe(source: Path, destination: Path) -> None:
    """Безопасно перемещает файл, логируя результат и не выбрасывая исключения наружу."""
    try:
        shutil.move(str(source), str(destination))
        print(f"[OK] Перемещен: {source.name} -> {destination.parent.name}/{destination.name}")
    except Exception as error:
        print(f"[ERROR] Не удалось переместить '{source.name}': {error}")


def sort_downloads() -> None:
    downloads_dir = Path.home() / "Downloads"
    script_path = Path(__file__).resolve()

    rules = {
        ".pdf": "Документы",
        ".doc": "Документы",
        ".docx": "Документы",
        ".txt": "Документы",
        ".xlsx": "Документы",
        ".pptx": "Документы",
        ".jpg": "Изображения",
        ".jpeg": "Изображения",
        ".png": "Изображения",
        ".gif": "Изображения",
        ".bmp": "Изображения",
        ".webp": "Изображения",
        ".exe": "Инсталлеры",
        ".msi": "Инсталлеры",
        ".mp4": "Видео",
        ".mkv": "Видео",
        ".avi": "Видео",
        ".mov": "Видео",
        ".mp3": "Аудио",
        ".wav": "Аудио",
        ".flac": "Аудио",
        ".zip": "Архивы",
        ".rar": "Архивы",
        ".7z": "Архивы",
        ".tar": "Архивы",
        ".gz": "Архивы",
        ".py": "Код",
        ".js": "Код",
        ".html": "Код",
        ".css": "Код",
        ".json": "Код",
        ".csv": "Данные",
        ".xml": "Данные",
    }

    print(f"[INFO] Обрабатывается папка: {downloads_dir}")
    print("[INFO] Поддерживаемые категории и расширения:")
    category_to_exts: dict[str, list[str]] = {}
    for ext, category in sorted(rules.items()):
        category_to_exts.setdefault(category, []).append(ext)
    for category, exts in sorted(category_to_exts.items()):
        print(f"  - {category}: {', '.join(exts)}")

    try:
        if not downloads_dir.exists():
            print(f"[WARN] Папка не найдена: {downloads_dir}")
            return

        for item in downloads_dir.iterdir():
            # Не трогаем подпапки
            if not item.is_file():
                continue

            # Не перемещаем сам скрипт, если он лежит в Downloads
            try:
                if item.resolve() == script_path:
                    continue
            except Exception:
                # Если путь не удалось разрешить — просто продолжаем обработку
                pass

            extension = item.suffix.lower()
            if extension not in rules:
                continue

            target_dir = downloads_dir / rules[extension]
            target_dir.mkdir(parents=True, exist_ok=True)

            target_path = get_unique_target_path(target_dir, item.name)
            move_file_safe(item, target_path)

    except Exception as loop_error:
        print(f"[ERROR] Ошибка при обработке: {loop_error}")


if __name__ == "__main__":
    sort_downloads()
