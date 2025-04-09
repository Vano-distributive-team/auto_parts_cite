import pyodbc
import time
import os
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

DB_PATH = 'parts_db.accdb'  
HTML_OUTPUT = 'index.html'  
REFRESH_INTERVAL = 5  

def get_connection():
    """Устанавливает соединение с базой данных Access"""
    conn_str = (
        r'DRIVER={Microsoft Access Driver (*.mdb, *.accdb)};'
        f'DBQ={os.path.abspath(DB_PATH)};'
    )
    return pyodbc.connect(conn_str)

def fetch_parts_data(conn):
    """Извлекает данные о запчастях из базы"""
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM Parts') 
    
    columns = [column[0] for column in cursor.description]
    rows = cursor.fetchall()
    
    parts_data = []
    for row in rows:
        parts_data.append(dict(zip(columns, row)))
    
    return parts_data

def generate_html(data):
    """Генерирует каталог запчастей в HTML"""
    html = f"""
    <!DOCTYPE html>
    <html lang="ru">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Каталог автозапчастей</title>
        <style>
            body {{ font-family: Arial, sans-serif; margin: 20px; }}
            h1 {{ color: #2c3e50; }}
            .parts-table {{ 
                width: 100%; 
                border-collapse: collapse;
                margin-top: 20px;
            }}
            .parts-table th, .parts-table td {{
                border: 1px solid #ddd;
                padding: 12px;
                text-align: left;
            }}
            .parts-table th {{
                background-color: #3498db;
                color: white;
            }}
            .parts-table tr:nth-child(even) {{
                background-color: #f2f2f2;
            }}
            .parts-table tr:hover {{
                background-color: #e6f7ff;
            }}
            .original {{ color: #27ae60; font-weight: bold; }}
            .analog {{ color: #e67e22; }}
            .price {{ font-weight: bold; color: #c0392b; }}
            .last-update {{ 
                margin-top: 20px;
                color: #7f8c8d;
                font-size: 0.9em;
            }}
        </style>
    </head>
    <body>
        <h1>Каталог автозапчастей</h1>
        <p>Всего запчастей: {len(data)}</p>
        <table class="parts-table">
            <tr>
                <th>Название</th>
                <th>Артикул</th>
                <th>Модели авто</th>
                <th>Цена (руб)</th>
                <th>Тип</th>
                <th>Артикул производителя</th>
            </tr>
    """
    
    for part in data:
        part_type = ('<span class="original">Оригинал</span>' 
                    if not part.get('Аналог', False) 
                    else f'<span class="analog">Аналог</span>')
        
        manufacturer_code = part.get('Артикул производителя', '')
        
        html += f"""
            <tr>
                <td>{part.get('Название', '')}</td>
                <td>{part.get('Артикул', '')}</td>
                <td>{part.get('Модели авто', '')}</td>
                <td class="price">{part.get('Цена', 0):,}</td>
                <td>{part_type}</td>
                <td>{manufacturer_code if manufacturer_code else '-'}</td>
            </tr>
        """
    
    html += f"""
        </table>
        <div class="last-update">
            Последнее обновление: {time.strftime('%d.%m.%Y %H:%M:%S')}
        </div>
    </body>
    </html>
    """
    
    with open(HTML_OUTPUT, 'w', encoding='utf-8') as f:
        f.write(html)
    
    print(f"Каталог обновлен: {HTML_OUTPUT}")

class DBChangeHandler(FileSystemEventHandler):
    """Обработчик изменений в файле базы данных"""
    def on_modified(self, event):
        if event.src_path.endswith(DB_PATH):
            print("\nОбнаружены изменения в базе данных. Обновление каталога...")
            update_catalog()

def update_catalog():
    """Обновляет HTML-каталог"""
    try:
        conn = get_connection()
        parts_data = fetch_parts_data(conn)
        generate_html(parts_data)
        conn.close()
    except Exception as e:
        print(f"Ошибка при обновлении каталога: {str(e)}")

def monitor_database():
    """Мониторит изменения в базе данных"""
    event_handler = DBChangeHandler()
    observer = Observer()
    observer.schedule(event_handler, path=os.path.dirname(os.path.abspath(DB_PATH)))
    observer.start()
    
    print(f"Мониторинг базы данных {DB_PATH} запущен...")
    print(f"HTML-каталог будет обновляться автоматически")
    print(f"Для выхода нажмите Ctrl+C\n")
    
    try:
        update_catalog()
        
        while True:
            time.sleep(REFRESH_INTERVAL)
    except KeyboardInterrupt:
        observer.stop()
        print("\nМониторинг остановлен")
    observer.join()

if __name__ == "__main__":
    if not os.path.exists(DB_PATH):
        print(f"Ошибка: файл базы данных '{DB_PATH}' не найден!")
        print("Убедитесь, что файл находится в той же директории, что и скрипт")
    else:
        monitor_database()