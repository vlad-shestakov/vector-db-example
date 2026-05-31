from pathlib import Path

from qdrant_client import QdrantClient, models

# Путь к локальной базе данных
DB_PATH = Path(__file__).parent.parent / "db" / "qdrant"

# Название коллекции
COLLECTION_NAME = "fruits"

# Те же документы что в Chroma-примере — для сравнимости результатов
DOCUMENTS = [
    {"id": 1, "text": "apple is a sweet red fruit", "category": "fruit"},
    {"id": 2, "text": "banana is a yellow tropical fruit", "category": "fruit"},
    {"id": 3, "text": "orange is a citrus fruit with vitamin C", "category": "fruit"},
    {"id": 4, "text": "grape is a small purple or green fruit", "category": "fruit"},
    {"id": 5, "text": "mango is a tropical sweet fruit from Asia", "category": "fruit"},
]

QUERY_TEXT = "sweet tropical fruit"


def run():
    print("=== Qdrant + fastembed пример ===\n")

    # Подключение к локальной базе (файловый режим, без Docker)
    # fastembed автоматически используется для эмбедингов при вызове client.add/query
    client = QdrantClient(path=str(DB_PATH))
    print(f"База данных: {DB_PATH}")

    # Удалить коллекцию если уже существует (для повторного запуска)
    if client.collection_exists(COLLECTION_NAME):
        client.delete_collection(COLLECTION_NAME)
        print(f"Коллекция '{COLLECTION_NAME}' удалена (пересоздание)")

    # Создать коллекцию через fastembed-конфиг (именованный вектор)
    fastembed_params = client.get_fastembed_vector_params()
    vector_name = next(iter(fastembed_params))
    client.create_collection(
        collection_name=COLLECTION_NAME,
        vectors_config=fastembed_params,
    )
    print(f"Коллекция '{COLLECTION_NAME}' создана\n")

    # Добавить документы — fastembed вычисляет эмбединги через models.Document
    print("Добавление документов...")
    client.upsert(
        collection_name=COLLECTION_NAME,
        points=[
            models.PointStruct(
                id=doc["id"],
                vector={vector_name: models.Document(text=doc["text"], model=client.embedding_model_name)},
                payload={"text": doc["text"], "category": doc["category"]},
            )
            for doc in DOCUMENTS
        ],
    )
    print(f"Добавлено {len(DOCUMENTS)} документов\n")

    # Семантический поиск — эмбединг запроса вычисляется через models.Document
    print(f"Запрос: '{QUERY_TEXT}'")
    response = client.query_points(
        collection_name=COLLECTION_NAME,
        query=models.Document(text=QUERY_TEXT, model=client.embedding_model_name),
        using=vector_name,
        limit=3,
        with_payload=True,
    )

    print("\nРезультаты поиска:")
    for i, point in enumerate(response.points, 1):
        text = point.payload.get("text", "")
        print(f"  {i}. [{point.score:.4f}] {text}")

    print("\n=== Готово ===")


if __name__ == "__main__":
    run()
