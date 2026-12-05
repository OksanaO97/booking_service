Barbershop Booking Service & REST API

Полноценный веб-сервис и REST API на Django для автоматизации работы барбершопа: онлайн-запись клиентов на стрижки, 
витрина мастеров и услуг, сопутствующие товары, система отзывов с автоматическим пересчётом рейтинга и личные кабинеты.



Стек технологий

Backend: Python 3, Django (MVT, ORM, Forms, Signals, Admin, Transaction), Django REST Framework (DRF)
Frontend (веб-интерфейс): HTML5, CSS3, Bootstrap, Django Templates 
Аутентификация и безопасность:
Веб-часть: сессионная аутентификация Django, защита закрытых страниц и форм через `LoginRequiredMixin`
REST API: JWT (`djangorestframework-simplejwt`), `TokenAuthentication`, `IsAuthenticated` и кастомный пермишен проверки 
чёрного списка токенов (`IsNotBlacklisted`)
Документация API: OpenAPI 3.0 / Swagger UI (`drf-spectacular`)
База данных: PostgreSQL (агрегации, оптимизация N+1 запросов через кастомные менеджеры моделей)




Ключевые возможности и архитектура

Классическая веб-часть (Django MVT)
    Каталог и витрина барбершопа: просмотр списка мастеров с актуальным рейтингом, доступных услуг и сопутствующих товаров.
    Онлайн-запись и управление визитами: создание бронирований через Django Forms с валидацией данных и доступом к закрытым разделам 
только для авторизованных пользователей (`LoginRequiredMixin`).
    Отзывы и оценки: публикация комментариев и оценок мастерам прямо через интерфейс сайта.
    Административная панель: кастомизированная Django Admin для управления барберами, клиентами, записями, услугами и модерации отзывов.


REST API (Django REST Framework)
Управление бронированиями (`BookingViewSet`):
    Полный CRUD на базе `ModelViewSet` и `DefaultRouter` (с корневой точкой входа `API Root`).
    Разделение сериализаторов под разные операции (`BookingListSerializer` для списка, `BookingDetailSerializer` для детальной карточки, `BookingCreateSerializer` и `BookingUpdateSerializer` для создания и редактирования с кастомной валидацией времени визита и названия).
    Разграничение прав и изоляция данных: автоматическая привязка текущего клиента при создании (`perform_create`), запрет на указание или подмену владельца через API, фильтрация выборки в `get_queryset()` (клиент видит и меняет только свои записи, администратор — все), а также кастомный пермишен `CommentPermission` для защиты отзывов от изменения и удаления посторонними пользователями.
    Фильтрация, поиск и сортировка: кастомный `BookingFilter` (`django-filter`) для фильтрации по статусу и диапазону дат (`created_at`, `updated_at`, `visit_time`), полнотекстовый поиск (`SearchFilter` по названию и описанию) и сортировка (`OrderingFilter` по дате создания и времени визита).
    Дополнительные `@action`-эндпоинты: получение личных и активных бронирований с фильтрацией и пагинацией (`my_bookings`, `active`), а также безопасная отмена и подтверждение записи с проверкой допустимости переходов статуса и времени визита (`cancel`, `confirm`).
Интерактивная документация: автоматическая генерация схемы OpenAPI и тестирование запросов в Swagger UI (`drf-spectacular`, `@extend_schema`).


Общая бизнес-логика и оптимизация
Автоматизация на сигналах (`signals`):
    Пересчёт среднего рейтинга барбера (`Avg('rating')`) при сохранении, изменении или удалении отзыва (`post_save`, `post_delete`).
    Автоматическое присвоение статуса лояльности клиента (`NOOB`, `REGULAR`, `VIP`) в зависимости от количества завершённых визитов.
    Автоматическое создание профиля `Barber` или `Client` при регистрации нового пользователя `User` (`get_or_create`).
Производительность: кастомные менеджеры моделей (`all_optimize()`) для устранения проблемы N+1 запросов и кастомный пагинатор (`CustomPaginator`).



Локальный запуск проекта

 1. Клонирование репозитория и создание виртуального окружения
```bash
git clone <URL_вашего_репозитория>
cd <папка_проекта>
python3 -m venv .venv
source .venv/bin/activate  # для Linux / macOS
# .venv\Scripts\activate   # для Windows
```

 2. Установка зависимостей
```bash
pip install -r requirements.txt
```

 3. Настройка переменных окружения
Создайте файл `.env` в корне проекта (на основе `.env.example`) и укажите параметры подключения к PostgreSQL, `SECRET_KEY` и `DEBUG`.

 4. Применение миграций и создание суперпользователя
```bash
python src/manage.py migrate
python src/manage.py createsuperuser
```

 5. Запуск сервера разработки
```bash
python src/manage.py runserver
```



Основные разделы и документация

Главная страница веб-сервиса: `http://127.0.0.1:8000/booking_manager/home/`
Админ-панель Django: `http://127.0.0.1:8000/admin/`
Swagger UI (документация REST API): `http://127.0.0.1:8000/api/schema/swagger-ui/`
OpenAPI Schema:`http://127.0.0.1:8000/api/schema/`

Основные маршруты REST API (`v1`):
Аутентификация и управление токенами:
`GET /booking_manager/api/v1/` — корневая страница API (`API Root` от `DefaultRouter`)
`GET, POST /booking_manager/api/v1/bookings/` — список бронирований (с фильтрацией, поиском, сортировкой и пагинацией) и создание новой записи с автопривязкой клиента
`GET, PUT, PATCH, DELETE /booking_manager/api/v1/bookings/{id}/` — детальный просмотр, обновление и удаление конкретного бронирования
`GET /booking_manager/api/v1/bookings/my_bookings/` — список всех бронирований текущего авторизованного пользователя
`GET /booking_manager/api/v1/bookings/active/` — список активных бронирований (с учётом прав доступа)
`POST, PATCH /booking_manager/api/v1/bookings/{id}/cancel/` — отмена бронирования с проверкой допустимости перехода
`POST, PATCH /booking_manager/api/v1/bookings/{id}/confirm/` — подтверждение бронирования с проверкой допустимости перехода
`GET /booking_manager/api/v1/barbers/`, `/clients/`, `/services/`, `/products/`, `/comments/` — эндпоинты мастеров, клиентов, услуг, товаров и отзывов
