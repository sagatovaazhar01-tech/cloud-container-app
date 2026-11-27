# Cloud Container App

Практическая работа по Cloud Computing. Веб-приложение на Python и Flask упаковывается в Docker-образ и запускается через Gunicorn.

| Маршрут | Ответ |
| --- | --- |
| `GET /` | HTML-страница приложения |
| `GET /health` | JSON `{"status":"ok"}` |

## Локальный запуск на Mac

Запустите Docker Desktop и выполните из папки проекта:

```sh
docker build -t cloud-container-app .
docker run --rm -d --name cloud-container-app -p 127.0.0.1:8080:10000 cloud-container-app
docker ps --filter name=cloud-container-app
curl -i http://127.0.0.1:8080/
curl -i http://127.0.0.1:8080/health
```

Оба маршрута должны вернуть HTTP 200. Чтобы завершить работу контейнера, выполните `docker stop cloud-container-app`.

## Развёртывание на Render

Создайте **Web Service** из [публичного репозитория](https://github.com/sagatovaazhar01-tech/cloud-container-app). Выберите среду **Docker** и тип экземпляра **Free**. Используйте Dockerfile из корня репозитория и путь проверки состояния `/health`. Gunicorn слушает порт из переменной `PORT` с локальным значением по умолчанию 10000.

После публикации откройте URL сервиса и добавьте к нему `/health` для проверки JSON-ответа. После простоя бесплатному сервису может потребоваться время на запуск.
