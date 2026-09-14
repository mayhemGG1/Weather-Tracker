# WeatherTrack

Django-додаток для відстеження погоди в обраних містах. Користувач реєструється, додає міста, переглядає поточну погоду та історію змін по кожному з них.

## Функціонал

- Реєстрація та авторизація користувачів
- Додавання міст із автоматичним отриманням погоди через OpenWeatherMap API
- Історія запитів по кожному місту, збережена в базі даних
- Графік зміни температури (Chart.js)
- Оновлення погоди за кнопкою
- Django admin для перегляду всіх даних
- Кожен користувач бачить лише свої міста — доступ до чужих закритий

## Стек

- Python 3, Django
- SQLite (стандартна база Django, для продакшену можна замінити на PostgreSQL)
- requests — для запитів до OpenWeatherMap
- Bootstrap 5 — верстка
- Chart.js — графік температури
- python-decouple — зберігання API-ключа поза кодом

## Структура проекту

```
weathertrack/
├── weathertrack/       # налаштування проекту, головні urls
├── weather/
│   ├── models.py       # City, WeatherRecord
│   ├── services.py     # запит до OpenWeatherMap, обробка помилок
│   ├── views.py
│   ├── forms.py
│   ├── urls.py
│   ├── tests.py        # unit-тести для services.py та views.py
│   └── templates/
└── templates/           # base.html, шаблони авторизації
```

Логіка виклику зовнішнього API винесена в окремий файл `services.py`, а не розкидана по views. Це спрощує тестування і робить код зрозумілішим.

## Встановлення та запуск

1. Клонуйте репозиторій і перейдіть у папку проекту:

```bash
git clone https://github.com/mayhemGG1/Weather-Tracker
cd weathertrack
```

2. Створіть і активуйте віртуальне середовище:

```bash
python3 -m venv venv
source venv/bin/activate
```

3. Встановіть залежності:

```bash
pip install -r requirements.txt
```

4. Отримайте безкоштовний API-ключ на [openweathermap.org](https://openweathermap.org/api) і створіть файл `.env` у корені проекту:

```
OPENWEATHER_API_KEY=ваш_ключ
```

5. Застосуйте міграції та створіть суперкористувача:

```bash
python manage.py migrate
python manage.py createsuperuser
```

6. Запустіть сервер:

```bash
python manage.py runserver
```

Додаток буде доступний за адресою `http://127.0.0.1:8000/`.

## Тестування

```bash
python manage.py test
```

Тестами покрито: виклик API (`requests.get` підміняється фейковою відповіддю, тому реальних звернень до OpenWeatherMap під час тестів не відбувається) та перевірку, що користувач не може відкрити чуже місто.

## Можливі напрямки розвитку

- Автоматичне оновлення погоди за розкладом (Celery + Redis)
- Сповіщення при різкій зміні температури
- Пагінація історії для міст із великою кількістю записів