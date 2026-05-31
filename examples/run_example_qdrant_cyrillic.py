from pathlib import Path

from qdrant_client import QdrantClient, models

# Путь к локальной базе данных
DB_PATH = Path(__file__).parent.parent / "db" / "qdrant"

# Название коллекции (отдельная от англоязычного примера)
COLLECTION_NAME = "fruits_cyrillic"

# intfloat/multilingual-e5-large — многоязычная модель, поддерживает русский и другие языки.
# BAAI/bge-small-en из основного примера обрабатывает только английский текст.
EMBEDDING_MODEL = "intfloat/multilingual-e5-large"

# Документы: латиница, кириллица, смешанный текст
DOCUMENTS = [
    {"id": 1, "text": "apple is a sweet red fruit",                          "lang": "en"},
    {"id": 2, "text": "banana is a yellow tropical fruit",                    "lang": "en"},
    {"id": 3, "text": "яблоко — сладкий красный фрукт",                      "lang": "ru"},
    {"id": 4, "text": "банан — жёлтый тропический фрукт",                    "lang": "ru"},
    {"id": 5, "text": "манго — тропический сладкий фрукт из Азии",           "lang": "ru"},
    {"id": 6, "text": "orange апельсин — цитрусовый фрукт с витамином C",    "lang": "mix"},
]

# Три запроса: русский, английский, смешанный
QUERIES = [
    ("сладкий тропический фрукт",  "RU → ожидаем: банан, манго, apple/banana"),
    ("sweet tropical fruit",        "EN → ожидаем: banana, mango"),
    ("банан banana",               "mix → перекрёстный поиск"),
    ("banana банан",               "mix → перекрёстный поиск"),
]


def run():
    print("=== Qdrant + fastembed: кириллица и латиница ===\n")

    client = QdrantClient(path=str(DB_PATH))

    # Переключаем fastembed на многоязычную модель до получения параметров вектора.
    # get_fastembed_vector_params() вернёт конфиг для текущей (уже установленной) модели.
    client.set_model(EMBEDDING_MODEL)
    fastembed_params = client.get_fastembed_vector_params()
    vector_name = next(iter(fastembed_params))

    print(f"Модель: {EMBEDDING_MODEL}")
    print(f"Вектор: {vector_name}, размер: {next(iter(fastembed_params.values())).size}")
    print(f"База данных: {DB_PATH}\n")

    if client.collection_exists(COLLECTION_NAME):
        client.delete_collection(COLLECTION_NAME)
        print(f"Коллекция '{COLLECTION_NAME}' удалена (пересоздание)")

    client.create_collection(
        collection_name=COLLECTION_NAME,
        vectors_config=fastembed_params,
    )
    print(f"Коллекция '{COLLECTION_NAME}' создана\n")

    print("Добавление документов...")
    client.upsert(
        collection_name=COLLECTION_NAME,
        points=[
            models.PointStruct(
                id=doc["id"],
                vector={vector_name: models.Document(text=doc["text"], model=client.embedding_model_name)},
                payload={"text": doc["text"], "lang": doc["lang"]},
            )
            for doc in DOCUMENTS
        ],
    )
    for doc in DOCUMENTS:
        print(f"  [{doc['lang']:3}] {doc['text']}")
    print(f"\nДобавлено {len(DOCUMENTS)} документов\n")

    for query_text, comment in QUERIES:
        print(f"Запрос: '{query_text}'  ({comment})")
        response = client.query_points(
            collection_name=COLLECTION_NAME,
            query=models.Document(text=query_text, model=client.embedding_model_name),
            using=vector_name,
            limit=3,
            with_payload=True,
        )
        for i, point in enumerate(response.points, 1):
            lang = point.payload.get("lang", "?")
            text = point.payload.get("text", "")
            print(f"  {i}. [{point.score:.4f}] [{lang:3}] {text}")
        print()

    print("=== Готово ===")


if __name__ == "__main__":
    run()
