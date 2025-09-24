from django.http import HttpResponse

# Общий стиль (тот же, что раньше)
style = """
    <style>
        body {
            font-family: Arial, sans-serif;
            background: linear-gradient(135deg, #74ebd5, #ACB6E5);
            height: 100vh;
            margin: 0;
            display: flex;
            justify-content: center;
            align-items: center;
            text-align: center;
        }
        .container {
            background: white;
            padding: 40px;
            border-radius: 15px;
            box-shadow: 0 8px 20px rgba(0,0,0,0.2);
            width: 500px;
        }
        h1 {
            color: #333;
            margin-bottom: 20px;
        }
        p {
            color: #555;
            margin-bottom: 20px;
        }
        nav a {
            text-decoration: none;
            color: #0077cc;
            font-weight: bold;
            margin: 0 10px;
            transition: 0.3s;
        }
        nav a:hover {
            color: #005fa3;
        }
    </style>
"""

# Главное меню (обновлённое — с Историей)
menu = """
    <nav>
        <a href="/">Главная</a> |
        <a href="/news/">Новости</a> |
        <a href="/management/">Руководство</a> |
        <a href="/facts/">Факты</a> |
        <a href="/contacts/">Контакты</a> |
        <a href="/history/">История</a>
    </nav>
"""

# Главная
def home(request):
    return HttpResponse(f"""
        {style}
        <div class="container">
            <h1>Главная страница</h1>
            <p>Добро пожаловать!</p>
            {menu}
        </div>
    """)

# Новости
def news(request):
    return HttpResponse(f"""
        {style}
        <div class="container">
            <h1>Новости города</h1>
            <p>Здесь будут свежие новости.</p>
            {menu}
        </div>
    """)

# Руководство
def management(request):
    return HttpResponse(f"""
        {style}
        <div class="container">
            <h1>Руководство города</h1>
            <p>Информация о мэре и руководителях.</p>
            {menu}
        </div>
    """)

# Факты
def facts(request):
    return HttpResponse(f"""
        {style}
        <div class="container">
            <h1>Факты о городе</h1>
            <p>Интересные факты о нашем городе.</p>
            {menu}
        </div>
    """)

# Контакты
def contacts(request):
    return HttpResponse(f"""
        {style}
        <div class="container">
            <h1>Контакты</h1>
            <p>Пожарная: 101<br>Полиция: 102<br>Скорая: 103</p>
            {menu}
        </div>
    """)

# === Новый раздел "История" ===

def history(request):
    return HttpResponse(f"""
        {style}
        <div class="container">
            <h1>История города</h1>
            <p>Наш город имеет богатую историю, уходящую вглубь веков.</p>
            <p>
                <a href="/history/people/">Известные жители</a> |
                <a href="/history/photos/">Исторические фото</a>
            </p>
            {menu}
        </div>
    """)

def history_people(request):
    return HttpResponse(f"""
        {style}
        <div class="container">
            <h1>Известные жители города</h1>
            <p>Здесь можно разместить информацию о выдающихся личностях.</p>
            {menu}
        </div>
    """)

def history_photos(request):
    return HttpResponse(f"""
        {style}
        <div class="container">
            <h1>Исторические фотографии</h1>
            <p>Фотографии, отражающие развитие нашего города.</p>
            {menu}
        </div>
    """)
