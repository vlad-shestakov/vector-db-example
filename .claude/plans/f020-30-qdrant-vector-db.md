## Plan: Развернуть Qdrant локально с эмбедингами на лету

TL;DR: Использовать `qdrant-client` с локальным файловым хранением (без Docker) и `fastembed` — официальную лёгкую библиотеку эмбедингов от Qdrant. Добавить зависимости в `requirements.txt`, реализовать пример в `examples/run_example_qdrant.py`, подключить в `main.py`.

**Steps**
1. Добавить в `requirements.txt` зависимости: `qdrant-client[fastembed]>=1.9.0` — это установит и клиент, и `fastembed` одной командой.
2. Создать `examples/run_example_qdrant.py` с полным сценарием:
   - Подключиться к локальной базе: `QdrantClient(path="db/qdrant")`
   - Создать коллекцию с параметрами вектора (размерность, метрика COSINE)
   - Добавить 5 документов с текстом, метаданными и **автоматическим** вычислением эмбедингов через `fastembed`
   - Выполнить семантический поиск по текстовому запросу (эмбединг вычисляется на лету)
   - Вывести результаты с score
3. Обновить `main.py` — добавить вызов примера Qdrant.

**Relevant files**
- `main.py` — добавить вызов `run_example_qdrant`.
- `requirements.txt` — добавить `qdrant-client[fastembed]>=1.9.0`.
- `examples/run_example_qdrant.py` — новый файл примера (создать).
- `.claude/plans/f020-20-select-claude-other-vector-db.md` — сравнительный анализ БД (источник решения).

**Verification**
1. Установить зависимости: `pip install -r requirements.txt` (в существующем `.venv`).
2. Запустить `python examples/run_example_qdrant.py` — должен создать `db/qdrant/`, добавить документы и вывести топ-N результатов поиска со score.
3. Запустить `python main.py` — должен отработать без ошибок.
4. Убедиться что папка `db/qdrant/` создана и содержит файлы коллекции.

**Decisions / Assumptions**
- Хранение: локальный файловый режим `QdrantClient(path="db/qdrant")` — без Docker, без сервера.
- Эмбединги: `fastembed` (официальная библиотека Qdrant) — лёгкая, ONNX-based, работает без GPU, современная.
  - Модель по умолчанию: `BAAI/bge-small-en-v1.5` (33 МБ, 384 измерения) — быстрая и точная.
- Метрика расстояния: `COSINE` — стандарт для семантического поиска.
- Данные: 5 документов о фруктах (те же что в Chroma-примере — для сравнимости результатов).
- Окружение: существующий `.venv` в проекте.
- Интеграция: `main.py` вызывает пример через импорт.
- Комменты: на русском языке (по CLAUDE.md).
- Производительность: без специальных требований, стандартные настройки.

**Key API Pattern (Qdrant + fastembed)**
```python
from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams, PointStruct

# Локальное хранение без Docker
client = QdrantClient(path="db/qdrant")

# Создать коллекцию
client.create_collection(
    collection_name="fruits",
    vectors_config=VectorParams(size=384, distance=Distance.COSINE),
)

# fastembed: эмбединги вычисляются автоматически при добавлении
client.add(
    collection_name="fruits",
    documents=["apple is a red fruit", "banana is yellow"],
    metadata=[{"category": "fruit"}, {"category": "fruit"}],
    ids=[1, 2],
)

# Поиск по тексту — эмбединг вычисляется на лету
results = client.query(
    collection_name="fruits",
    query_text="sweet yellow fruit",
    limit=3,
)
```

**Further Considerations**
- `fastembed` при первом запуске скачает модель (~33 МБ) в кэш `~/.cache/fastembed/`.
- Для смены модели: передать `embedding_model="model-name"` в `QdrantClient`.
- Qdrant поддерживает фильтрацию по метаданным (`must`, `should`, `must_not`) — можно изучить позже.
- Для продакшена: тот же код работает с удалённым Qdrant-сервером, только изменить строку подключения.
