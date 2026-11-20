# Taxi Analytics

Учебный проект по анализу поездок такси во Владивостоке. Генератор создаёт
синтетические данные и записывает их в ClickHouse. Таблицы `taxi.drivers`
и `taxi.rides` связаны по `driver_id`.

## Запуск на Windows

Нужны Docker Desktop и Python 3.14. Команды выполняются в PowerShell
из корня проекта.

```powershell
Copy-Item .env.example .env
docker compose up -d --wait
python -m pip install uv
python -m uv run taxi-analytics
```

Если `.env` уже есть, проверь его настройки по `.env.example`. Для запуска
с Windows используется HTTP-порт `8123` и база `taxi`. Существующий `.env`
можно сохранить и пропустить команду копирования.

При первом запуске с учебными настройками генератор добавляет
4 водителей и 100 поездок. Повторный запуск добавляет новую пачку поездок.

## Проверка данных

```powershell
docker compose exec clickhouse clickhouse-client --user taxi --password taxi_local_dev --query "SELECT (SELECT count() FROM taxi.drivers) AS drivers, (SELECT count() FROM taxi.rides) AS rides"
```

На пустой базе после первого запуска ожидается 4 водителя и 100 поездок.