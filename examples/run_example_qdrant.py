from pathlib import Path

from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams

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

    # Создать коллекцию: размерность 384 (BAAI/bge-small-en-v1.5), метрика COSINE
    client.create_collection(
        collection_name=COLLECTION_NAME,
        vectors_config=VectorParams(size=384, distance=Distance.COSINE),
    )
    print(f"Коллекция '{COLLECTION_NAME}' создана (384 измерения, COSINE)\n")

    # Добавить документы — fastembed автоматически вычисляет эмбединги на лету
    print("Добавление документов...")
    client.add(
        collection_name=COLLECTION_NAME,
        documents=[doc["text"] for doc in DOCUMENTS],
        metadata=[{"category": doc["category"]} for doc in DOCUMENTS],
        ids=[doc["id"] for doc in DOCUMENTS],
    )
    print(f"Добавлено {len(DOCUMENTS)} документов\n")

    # Семантический поиск — эмбединг запроса вычисляется на лету
    print(f"Запрос: '{QUERY_TEXT}'")
    results = client.query(
        collection_name=COLLECTION_NAME,
        query_text=QUERY_TEXT,
        limit=3,
    )

    print("\nРезультаты поиска:")
    for i, result in enumerate(results, 1):
        score = result.score
        text = result.document
        print(f"  {i}. [{score:.4f}] {text}")

    print("\n=== Готово ===")


if __name__ == "__main__":
    run()
