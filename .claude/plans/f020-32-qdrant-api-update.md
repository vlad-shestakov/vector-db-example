# План: Переход на новый API qdrant-client (Document + query_points)

## Контекст

Методы `client.add()` и `client.query()` в qdrant-client 1.18 помечены как deprecated (планировалось убрать в 1.17, отложено). Новый API предлагает `upsert` с `models.Document` и `query_points` — более явный, типобезопасный и поддерживаемый.

**Файл для изменения:** `examples/run_example_qdrant.py`

---

## Изменения

### 1. Импорты

```python
# было
from qdrant_client import QdrantClient

# станет
from qdrant_client import QdrantClient, models
```

### 2. Добавление документов: `add()` → `upsert()` с `PointStruct + Document`

```python
# было
client.add(
    collection_name=COLLECTION_NAME,
    documents=[doc["text"] for doc in DOCUMENTS],
    metadata=[{"category": doc["category"]} for doc in DOCUMENTS],
    ids=[doc["id"] for doc in DOCUMENTS],
)

# станет
client.upsert(
    collection_name=COLLECTION_NAME,
    points=[
        models.PointStruct(
            id=doc["id"],
            vector=models.Document(text=doc["text"], model=client.embedding_model_name),
            payload={"text": doc["text"], "category": doc["category"]},
        )
        for doc in DOCUMENTS
    ],
)
```

> Текст добавляем в `payload["text"]`, чтобы можно было вывести его в результатах (в старом API `.document` возвращал текст автоматически, в новом этого нет).

### 3. Поиск: `query()` → `query_points()` с `Document`

```python
# было
results = client.query(
    collection_name=COLLECTION_NAME,
    query_text=QUERY_TEXT,
    limit=3,
)
for i, result in enumerate(results, 1):
    print(f"  {i}. [{result.score:.4f}] {result.document}")

# станет
response = client.query_points(
    collection_name=COLLECTION_NAME,
    query=models.Document(text=QUERY_TEXT, model=client.embedding_model_name),
    limit=3,
    with_payload=True,
)
for i, point in enumerate(response.points, 1):
    text = point.payload.get("text", "")
    print(f"  {i}. [{point.score:.4f}] {text}")
```

### 4. Создание коллекции — без изменений

`client.create_collection(vectors_config=client.get_fastembed_vector_params())` остаётся как есть.

---

## Ключевые детали API

- `client.embedding_model_name` → `"BAAI/bge-small-en"` (дефолт, совпадает с тем, что использует `get_fastembed_vector_params`)
- `query_points()` возвращает `QueryResponse` → `.points` — список `ScoredPoint` с полями `.id`, `.score`, `.payload`
- `models.Document` определён в `qdrant_client.http.models.models` (поля: `text`, `model`, `options`)

---

## Проверка

Запустить `start.bat` и убедиться:
- Нет deprecation warnings для `add` и `query`
- Выводится 3 результата с корректными score и текстом фрукта
