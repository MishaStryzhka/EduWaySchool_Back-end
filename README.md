# EduWay School · API уроків

Django 5.2, Django REST Framework і PostgreSQL. Перевірено з Python 3.12 та PostgreSQL 16.

## Локальний запуск

Створіть порожню базу eduway і користувача з доступом до неї. Для тестів потрібне право створювати тестову базу. Передайте пароль через PGPASSWORD. Для швидкого запуску без PostgreSQL можна задати LOCAL_SQLITE=1.

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
export DJANGO_SECRET_KEY="$(python -c 'import secrets; print(secrets.token_urlsafe(64))')"
export DJANGO_DEBUG=1
export PGHOST=localhost PGPORT=5432 PGUSER=eduway PGDATABASE=eduway
python manage.py migrate
python manage.py test
python manage.py import_pilot ../EduWaySchool_Front-end/app/data/lessons.json --publish
python manage.py createsuperuser
python manage.py runserver 127.0.0.1:8123
```

Використовуйте версію фронтенду зі стабільними id, version, order, courseId і moduleId. Без --publish нові уроки стануть чернетками. Повторний імпорт пропускає наявні id і не змінює публікацію.

## Робота редактора

В /admin/ створіть групу авторів із правами view_lesson, add_lesson, change_lesson. Редакторам додайте publish_lesson. Автори можуть змінювати лише чернетки. Для суттєво змінених вправ підвищуйте version, щоб учень почав нову версію з першого кроку.

Кожен урок має унікальний додатний номер і slug. У полі audio вкажіть шлях до наявного MP3 фронтенду або HTTPS-посилання. Зразки JSON для dialogue і questions є у файлі пілота. Потрібні дві вправи, щонайменше два варіанти в кожній і одна правильна відповідь з поясненнями для всіх варіантів.

## Публічне читання

- GET /api/v1/lessons/ повертає масив опублікованих уроків за порядком.
- GET /api/v1/lessons/{slug}/ повертає урок або 404 для чернетки чи невідомої адреси.

Задайте EDUWAY_LESSONS_URL=http://127.0.0.1:8123/api/v1/lessons/ у середовищі Next.js перед збіркою та запуском. Для розгортання потрібні постійний DJANGO_SECRET_KEY, DJANGO_ALLOWED_HOSTS через кому, вимкнений DEBUG, HTTPS та окрема роздача статики адмінки. Перевірте python manage.py check --deploy.
