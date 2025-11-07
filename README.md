# Prometheus+Grafana monitoring for assignment

## Запуск
1. Клонировать/скопировать эти файлы в папку.
2. Запустить:
   docker compose up -d --build

3. Проверки:
   - Prometheus: http://localhost:9090
   - Grafana: http://localhost:3000 (admin/admin)
   - PostgreSQL exporter: http://localhost:9187/metrics
   - Node exporter: http://localhost:9100/metrics
   - Custom exporter: http://localhost:8000/metrics

## Как протестировать
- Просмотреть targets: Prometheus → Status → Targets (все UP)
- В Prometheus выполнить PromQL из `promql_lists.txt` (см. ниже)

## Смоделировать нагрузку
- Postgres: использовать образ с pgbench:
  docker run --network host --rm postgres:16 pgbench -h localhost -U postgres -i -s 5 appdb
  docker run --network host --rm postgres:16 pgbench -h localhost -U postgres -c 10 -T 300 appdb

- Node: на хосте запустить `stress-ng` или `sysbench` (если есть).

## Экспорт дашбордов
В Grafana → Dashboard → Share → Export → Save JSON.

## GitHub
В репо обязательно положить:
- docker-compose.yml
- prometheus.yml
- prometheus_rules.yml
- queries.yml
- Dockerfile.custom
- custom_exporter.py
- README.md
- exported dashboard JSONs
