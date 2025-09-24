from django.shortcuts import render
import datetime


def index(request):
    # Получаем текущий день недели (0 = понедельник, 6 = воскресенье)
    day_number = datetime.datetime.today().weekday()

    # Сопоставляем день недели
    days = {
        0: "Понедельник",
        1: "Вторник",
        2: "Среда",
        3: "Четверг",
        4: "Пятница",
        5: "Суббота",
        6: "Воскресенье",
    }

    day_name = days[day_number]

    return render(request, "weekdays/index.html", {"day_name": day_name})
