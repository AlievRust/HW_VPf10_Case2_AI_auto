# Telegram-бот для разбора диалогов и генерации макета сайта

Бот принимает текстовый файл с транскрипцией диалога менеджера и клиента, извлекает из него структурированный бриф через Alice AI, генерирует изображение макета через Alice Art и возвращает в Telegram PDF-отчет с текстовой выжимкой и визуальным результатом.

## Что умеет проект

- принимает `.txt` файл с диалогом;
- проверяет доступ по списку `ALLOWED_USER_IDS`;
- отправляет транскрипт в Alice AI и получает JSON-бриф;
- формирует prompt для Alice Art и получает изображение;
- собирает HTML и рендерит PDF через WeasyPrint;
- показывает статус обработки в Telegram;
- логирует ключевые этапы и ошибки.

## Структура проекта

- `app/` - исходный код бота, интеграций и генерации отчета;
- `prompts/` - редактируемые системные промпты для Alice AI и Alice Art;
- `templates/` - HTML-шаблон PDF-отчета;
- `dialogue_*.txt` - тестовые транскрипции для проверки сценария;
- `tests/` - автотесты;
- `.env.example` - пример переменных окружения;
- `requirements.txt` - зависимости.

## Требования

- Python 3.13 или совместимая версия;
- виртуальное окружение `venv`;
- Telegram Bot Token;
- доступ к Yandex Cloud Alice AI / Alice Art;
- для WeasyPrint могут понадобиться системные библиотеки в зависимости от ОС.

## Быстрый старт

1. Создайте и активируйте виртуальное окружение:

```powershell
python -m venv .venv
.\\.venv\\Scripts\\Activate.ps1
```

2. Установите зависимости:

```powershell
pip install -r requirements.txt
```

3. Скопируйте `.env.example` в `.env` и заполните значения:

```powershell
Copy-Item .env.example .env
```

4. Запустите бота:

```powershell
python -m app.main
```

## Настройка `.env`

Обязательные переменные:

```env
TELEGRAM_BOT_TOKEN=123456:ABCDEF
YANDEX_CLOUD_FOLDER=b1g.....
YANDEX_CLOUD_API_KEY=your-yandex-cloud-api-key
YANDEX_CLOUD_MODEL=aliceai-llm/latest
YANDEX_CLOUD_MODEL_ART=aliceai-image-art-3.0/latest
ALLOWED_USER_IDS=123456789,987654321
TEMPERATURE=0.7
LOG_LEVEL=INFO
```

### Что означает каждая переменная

- `TELEGRAM_BOT_TOKEN` - токен Telegram-бота;
- `YANDEX_CLOUD_FOLDER` - folder/project id в Yandex Cloud;
- `YANDEX_CLOUD_API_KEY` - ключ для доступа к Alice AI и Alice Art;
- `YANDEX_CLOUD_MODEL` - модель для анализа текста;
- `YANDEX_CLOUD_MODEL_ART` - модель для генерации изображения;
- `ALLOWED_USER_IDS` - список разрешенных Telegram user id через запятую;
- `TEMPERATURE` - параметр креативности для анализа текста;
- `LOG_LEVEL` - уровень логирования, например `INFO` или `DEBUG`.

## Как пользоваться

1. Напишите боту `/start`.
2. Отправьте `.txt` файл с транскрипцией диалога менеджера и клиента.
3. Дождитесь статусов обработки:
   - бот читает файл;
   - бот обрабатывает текст через Alice AI;
   - бот генерирует картинку через Alice Art;
   - бот собирает PDF-отчет.
4. Получите PDF в ответном сообщении.

## Пример сценария

Для проверки можно использовать любой из файлов:

- `dialogue_01_ecommerce.txt`
- `dialogue_02_clinic.txt`
- `dialogue_03_saas.txt`

Их хватает, чтобы увидеть полный поток:

- извлечение структуры;
- генерацию визуального prompt;
- сборку отчета;
- отправку PDF в Telegram.

## Запуск проверок

```powershell
python -m compileall .
python -m pytest
```

## Примечания по WeasyPrint

Если генерация PDF на вашей системе не запускается, проверьте нативные зависимости WeasyPrint для вашей ОС.
На Windows это чаще всего связано не с кодом проекта, а с отсутствием системных библиотек, которые нужны движку рендеринга.

## Полезные файлы для редактирования

- `prompts/alice_ai_system.txt` - системный промпт анализа диалога;
- `prompts/alice_art_system.txt` - системный промпт генерации изображения;
- `templates/report.html` - шаблон PDF-отчета;
- `.env` - все секреты и настройки запуска.

## Лицензия

Пока не задана.
