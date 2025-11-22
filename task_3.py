import sys
from pathlib import Path

def parse_log_line(line: str) -> dict:

    try:
        parts = line.split(' ', 3)
        if len(parts) < 4:
            return {}
        return {
            'date': parts[0],
            'time': parts[1],
            'level': parts[2],
            'message': parts[3].strip()
        }
    except Exception:
        return {}

def load_logs(file_path: str) -> list:

    logs = []
    path = Path(file_path)
    
    if not path.exists():
        raise FileNotFoundError(f"Файл '{file_path}' не знайдено.")

    try:
        with open(path, 'r', encoding='utf-8') as file:
            for line in file:
                ##
                print(f"Читаю рядок: {line.strip()}")
                parsed_line = parse_log_line(line)
                if parsed_line:
                    logs.append(parsed_line)
    except Exception as e:
        print(f"Помилка при читанні файлу: {e}")
        
    return logs

def filter_logs_by_level(logs: list, level: str) -> list:

    return list(filter(lambda log: log['level'] == level.upper(), logs))

def count_logs_by_level(logs: list) -> dict:

    counts = {}
    for log in logs:
        level = log['level']
        counts[level] = counts.get(level, 0) + 1
    return counts

def display_log_counts(counts: dict):

    print(f"{'Рівень логування':<17} | {'Кількість':<10}")
    print("-" * 17 + "|" + "-" * 10)
    for level, count in counts.items():
        print(f"{level:<17} | {count:<10}")

def main():
    if len(sys.argv) < 2:
        print("Використання: python task_3.py /path/to/logfile.log [level]")
        return

    file_path = sys.argv[1]
    
    try:
        logs = load_logs(file_path)
        counts = count_logs_by_level(logs)
        display_log_counts(counts)

        if len(sys.argv) > 2:
            level = sys.argv[2]
            filtered_logs = filter_logs_by_level(logs, level)
            print(f"\nДеталі логів для рівня '{level.upper()}':")
            for log in filtered_logs:
                print(f"{log['date']} {log['time']} - {log['message']}")

    except FileNotFoundError as e:
        print(e)
    except Exception as e:
        print(f"Виникла помилка: {e}")

if __name__ == "__main__":
    main()        
