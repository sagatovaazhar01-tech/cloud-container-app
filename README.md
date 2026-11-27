# Cloud Container Demo

Учебное приложение по Cloud Computing на Python и Flask, версия 1.0.

| Маршрут | Результат при успешной проверке |
| --- | --- |
| `GET /` | HTTP 200 и JSON с полями `app`, `version`, `student` и `message` |
| `GET /health` | HTTP 200 и JSON `{"status":"ok"}` |

## Структура проекта

| Файл | Назначение |
| --- | --- |
| `app.py` | Маршруты Flask и запуск через Python |
| `requirements.txt` | Flask 3.1.2 и Gunicorn 23.0.0 |
| `Dockerfile` | Сборка образа и запуск Gunicorn с UID 10001 |
| `.dockerignore` | Исключение лишних файлов из контекста Docker |
| `.gitignore` | Исключение локального окружения, секретов и материалов сдачи из Git |
| `README.md` | Команды сборки, запуска и проверки |

## Запуск Flask на Mac

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python app.py
```

В другом окне терминала проверьте ответы. После проверки остановите Flask сочетанием Control+C в окне, где он запущен.

```sh
curl -i http://localhost:10000/
curl -i http://localhost:10000/health
```

Приложение слушает порт из `PORT`, по умолчанию 10000. Для запуска на другом порту используйте, например, `PORT=10001 python app.py`.

## Сборка и запуск Docker

Откройте Docker Desktop. Выполните команды из корня проекта.

```sh
docker build -t cloud-container-app:1.0 .
docker run --rm -p 10000:10000 --name cloud-demo cloud-container-app:1.0
```

Пока контейнер работает, выполните команды в другом окне терминала.

```sh
docker ps --filter name=cloud-demo
docker exec cloud-demo id
curl -i http://localhost:10000/
curl -i http://localhost:10000/health
```

Ожидаемый UID контейнера — 10001. Оба маршрута должны вернуть HTTP 200. Контейнер можно остановить сочетанием Control+C или командой `docker stop cloud-demo`.

## Render

Параметры веб-сервиса — ветка `main`, среда **Docker**, тип экземпляра **Free**, Dockerfile в корне проекта. Путь проверки состояния задаётся в настройках сервиса как `/health`. Gunicorn использует переменную `PORT`.

- [Репозиторий GitHub](https://github.com/sagatovaazhar01-tech/cloud-container-app)
- [Приложение на Render](https://cloud-container-app-sagatova.onrender.com/)
- [Проверка состояния Render](https://cloud-container-app-sagatova.onrender.com/health)
