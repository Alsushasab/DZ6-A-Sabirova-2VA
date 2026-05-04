# app.py
# Это ваш первый веб-сервер на Flask

from flask import Flask

# Создаём приложение
app = Flask(__name__)

# Создаём маршрут для главной страницы
@app.route('/')
def home():
    return '''
    <!DOCTYPE html>
    <html>
    <head>
        <title>Мой первый сервер</title>
        <style>
            body {
                font-family: Arial, sans-serif;
                text-align: center;
                margin-top: 50px;
                background: linear-gradient(135deg, #667eea, #764ba2);
                color: white;
            }
            h1 { font-size: 48px; }
            .info { background: rgba(255,255,255,0.2); padding: 20px; border-radius: 10px; display: inline-block; }
        </style>
    </head>
    <body>
        <h1>🚀 Мой первый сервер на Flask!</h1>
        <div class="info">
            <p>🎉 Поздравляю! Сервер работает!</p>
            <p>📅 Текущее время: <span id="time"></span></p>
        </div>
        <script>
            document.getElementById('time').textContent = new Date().toLocaleString('ru-RU');
        </script>
    </body>
    </html>
    '''

# Создаём страницу "О себе"
@app.route('/about')
def about():
    return '''
    <h1>📖 О себе</h1>
    <p><strong>Имя:</strong> Алсу</p>
    <p><strong>Группа:</strong> 09.02.07-2ВА</p>
    <p><strong>Где учусь:</strong> Казанский колледж технологии и дизайна</p>
    <p><strong>Почему выбрал(а) IT:</strong> Мне всегда нравилась эта сфера</p>
    <a href="/">← На главную</a>
    '''

# Создаём страницу "Контакты"
@app.route('/contacts')
def contacts():
    return '''
    <h1>📞 Контакты</h1>
    <p><strong>Email:</strong> alsushasab@mail.ru</p>
    <p><strong>Telegram:</strong> allsusshaa</p>
    <p><strong>GitHub:</strong> Alsushasab</p>
    <a href="/">← На главную</a>
    '''

# Запуск сервера
if __name__ == '__main__':
    app.run(debug=True)
