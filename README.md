# devopstest

Тестовое задание.

# Описание

Проект состоит из трех разделов:

1. Разработка Python-скрипта для выполнения HTTP-запросов и обработки HTTP-статусов.
2. Упаковка скрипта в Docker-контейнер.
3. Автоматизация запуска контейнера и проверки результата с помощью Ansible.

# Раздел 1 — Python-скрипт

В папке razdel1 находится Python-скрипт app.py.

Скрипт выполняет 5 HTTP-запросов к сервису:


https://tools-httpstatus.pickup-services.com/


Обработка ответов:

- HTTP 1xx, 2xx, 3xx:
  - вывод статуса и тела ответа в консоль;
- HTTP 4xx, 5xx:
  - генерация exception;
  - вывод ошибки в консоль.

# Запуск

cd razdel1
python3 app.py

# Раздел 2 — Docker

В папке razdel2_docker находится Dockerfile для запуска Python-скрипта внутри контейнера.

Используется базовый образ:

ubuntu:22.04

Контейнер:

- устанавливает Python и зависимости;
- копирует скрипт;
- запускает его автоматически при старте контейнера.

# Сборка Docker-образа

cd razdel2_docker
sudo docker build --network=host -t http-status-script .

# Запуск контейнера

sudo docker rm -f http-status-test
sudo docker run --name http-status-test http-status-script

# Проверка логов

sudo docker logs http-status-test


# Раздел 3 Ansible

В папке razdel3_ansible находится Ansible playbook.

Playbook выполняет:

- проверку Docker;
- сборку Docker-образа;
- удаление старого контейнера;
- запуск нового контейнера;
- получение результата через docker logs;
- вывод логов через Ansible.

## Запуск playbook

cd razdel3_ansible
ansible-playbook -i inventory.ini playbook.yml 

# Используемые технологии

- Python 3
- requests
- Docker
- Ubuntu 22.04
- Ansible
