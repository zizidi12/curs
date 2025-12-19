# MVNO B2B GEO Dataset Scraper

CLI проект для сбора датасета по теме «Smart MVNO / MVNO для B2B в России». Инструмент ищет релевантные материалы на площадках Banki.ru, VC.ru, Reddit, Habr, Sravni.ru, Otzovik и TAdviser, извлекает заголовки/лиды, фильтрует новости и нерелевантные страницы, затем сохраняет результаты в CSV и XLSX.

## Требования

- Python 3.11+
- Playwright (для JS-heavy страниц) + установленный браузер

## Установка

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m playwright install chromium
```

## Запуск

```bash
python -m src.main \
  --max-results-per-source 200 \
  --per-keyword 30 \
  --output ./output/mvno_b2b_ru.xlsx \
  --cache ./cache
```

Дополнительные параметры:

- `--since YYYY-MM-DD` и `--until YYYY-MM-DD` — фильтр по дате публикации.
- `--headless` — запуск Playwright в headless режиме.

## Структура

```
/src
  main.py
  config.py
  discovery/
  parsing/
  tagging/
  utils/
  filtering.py
/tests
/output
/cache
```

## Тесты

```bash
pytest
```
