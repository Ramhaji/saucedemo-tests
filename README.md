# UI & API Test Automation Framework (Python + Playwright + Pytest)

[![Allure Report](https://img.shields.io/badge/Allure_Report-Live_Dashboard-brightgreen?style=for-the-badge)](https://ramhaji.github.io/saucedemo-tests/)
> **Интерактивный отчёт о последнем прогоне автотестов (CI/CD):** [Открыть Allure Report в браузере](https://ramhaji.github.io/saucedemo-tests/)
> *(Отчёт генерируется автоматически через GitHub Actions при каждом пуше и содержит историю прогонов, шаги запросов и результаты UI/API проверок).*

Базовый шаблон фреймворка для автоматизации UI- и API-тестирования на Python с использованием паттерна Page Object Model (POM) и генерацией отчетов Allure.

## Стек технологий
* **Язык:** Python 3.11+
* **Тестовый фреймворк:** Pytest
* **UI-автоматизация:** Playwright
* **API-автоматизация:** Requests
* **Отчетность:** Allure Report

## Структура проекта

```text
qa-automation-template/
├── config/
│   └── settings.py          # URL-адреса, таймауты и креды из .env
├── pages/
│   └── base_page.py         # Базовый класс страницы с общими методами
├── tests/
│   ├── api/                 # API-тесты на requests
│   └── ui/                  # UI-тесты на playwright
├── utils/
│   └── api_client.py        # Обертка над requests (логирование, сессии)
├── .env.example             # Шаблон переменных окружения
├── .gitignore               # Исключения для Git
├── conftest.py              # Глобальные фикстуры Pytest
├── pytest.ini               # Конфигурация запуска Pytest
├── requirements.txt         # Зависимости проекта
└── README.md                # Документация проекта
```

## Быстрый старт

1. Клонируйте репозиторий:
   ```bash
   git clone <url-вашего-репозитория>
   cd qa-automation-template
   ```

2. Создайте и активируйте виртуальное окружение:
   ```bash
   python -m venv .venv
   # Для Windows:
   .venv\Scripts\activate
   # Для macOS/Linux:
   source .venv/bin/activate
   ```

3. Установите зависимости и браузеры Playwright:
   ```bash
   pip install -r requirements.txt
   playwright install chromium
   ```

4. Создайте файл `.env` на основе `.env.example` и заполните тестовые данные.

## Запуск тестов

* Запустить все тесты:
  ```bash
  pytest
  ```
* Запустить только UI- или API-тесты:
  ```bash
  pytest -m ui
  pytest -m api
  ```
* Сгенерировать и открыть отчет Allure:
  ```bash
  allure serve allure-results
  ```
