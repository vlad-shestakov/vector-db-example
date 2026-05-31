# Plan: Обзор векторных БД и локальный деплой на Python

## Context

Проект уже содержит реализацию ChromaDB на ветке `f001-add-chroma-db`. Текущая ветка `f002-add-db2-claude` предназначена для добавления второй векторной БД для сравнения и дальнейшего изучения технологий. Цель — развернуть ещё одну локальную векторную БД без Docker, сравнимую по простоте с Chroma.

---

## Обзор: популярные векторные БД для локального Python

| БД | Хранение | Docker | Python API | Поиск | Подходит локально |
|---|---|---|---|---|---|
| **ChromaDB** | Файл (SQLite+Parquet) | Нет | Отличный | HNSW | ✅ Уже реализовано |
| **LanceDB** | Файл (Lance/Arrow) | Нет | Отличный | HNSW+IVF | ✅ Рекомендую |
| **Qdrant** | Файл / in-memory | Опционально | Отличный | HNSW | ✅ Хорошая альтернатива |
| **FAISS** | Ручное сохранение | Нет | Хороший | Много типов | ⚠️ Нет встроенной персистентности |
| **Annoy** | Файл (read-only) | Нет | Простой | ANN | ⚠️ Нельзя обновлять после сборки |
| **Hnswlib** | Файл | Нет | Простой | HNSW | ⚠️ Только поиск, без метаданных |
| **Milvus Lite** | Файл (SQLite) | Нет | Хороший | HNSW+IVF | ✅ Но тяжелее |
| **Weaviate** | RAM / Docker | Нужен | Хороший | HNSW | ❌ Требует Docker |
| **Pinecone** | Облако | N/A | Хороший | HNSW | ❌ Только облако |
| **pgvector** | PostgreSQL | Нужен | Через SQLAlchemy | Точный+HNSW | ❌ Требует PostgreSQL |

---

## Рекомендация: LanceDB

**Почему LanceDB:**
- Чистый Python, без Docker, файловое хранение в формате Lance (Apache Arrow)
- Встроенная поддержка метаданных и фильтрации
- Современный API (`db.create_table()`, `table.search()`)
- Быстрее Chroma на больших объёмах данных
- Поддерживает полнотекстовый + векторный гибридный поиск
- Хорошо подходит для сравнения с Chroma в рамках этого проекта

---

## Реализация

### Файлы к созданию

1. **`examples/run_example_lancedb.py`** — пример с LanceDB, аналогичный `examples/run_example.py` из ветки f001:
   - Инициализация LanceDB с файловым хранением в `db/lancedb/`
   - Добавление коллекции с документами, метаданными и эмбеддингами
   - Векторный поиск с `table.search(query_vector).limit(n).to_list()`

2. **`requirements.txt`** — добавить `lancedb>=0.6.0`

3. **`main.py`** — добавить вызов примера LanceDB

### Структура примера (`run_example_lancedb.py`)

```
1. Импорт lancedb, numpy, pathlib
2. Определить вспомогательную функцию text_to_vector(text) — та же что в Chroma-примере
3. Открыть/создать базу: lancedb.connect("db/lancedb")
4. Создать таблицу с полями: id, text, category, vector
5. Добавить 5 документов (те же фрукты что в Chroma-примере — для сравнимости)
6. Выполнить поиск по вектору запроса
7. Вывести результаты
```

### Схема данных LanceDB

```python
import lancedb
import pyarrow as pa

schema = pa.schema([
    pa.field("id", pa.string()),
    pa.field("text", pa.string()),
    pa.field("category", pa.string()),
    pa.field("vector", pa.list_(pa.float32(), list_size=DIM)),
])
```

---

## Релевантные файлы

- [examples/run_example.py](examples/run_example.py) — эталон структуры (на ветке f001, нужно посмотреть)
- [main.py](main.py) — точка входа
- [requirements.txt](requirements.txt) — зависимости
- [.claude/plans/f010-20-select-dbs.md](.claude/plans/f010-20-select-dbs.md) — предыдущая сравнительная оценка

---

## Проверка

1. `pip install lancedb` — убедиться что устанавливается без ошибок
2. `python examples/run_example_lancedb.py` — запустить пример, убедиться что создаётся `db/lancedb/` и возвращаются результаты поиска
3. `python main.py` — убедиться что точка входа работает
4. Проверить что файлы базы созданы в `db/lancedb/`
