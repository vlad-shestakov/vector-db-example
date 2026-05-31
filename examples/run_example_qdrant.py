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

    # Подключаемся к Qdrant в файловом режиме (без сервера и Docker).
    # Данные хранятся локально в папке DB_PATH.
    client = QdrantClient(path=str(DB_PATH))
    print(f"База данных: {DB_PATH}")

    # Удаляем коллекцию если она уже существует — чтобы пример работал при повторном запуске чисто.
    if client.collection_exists(COLLECTION_NAME):
        client.delete_collection(COLLECTION_NAME)
        print(f"Коллекция '{COLLECTION_NAME}' удалена (пересоздание)")

    # get_fastembed_vector_params() возвращает готовый конфиг вектора для модели BAAI/bge-small-en:
    #   размер 384, метрика cosine, имя вектора "fast-bge-small-en".
    # Сохраняем имя вектора — оно нужно при upsert и query_points, чтобы указать,
    # в каком именно именованном векторе искать / куда записывать.
    fastembed_params = client.get_fastembed_vector_params()
    vector_name = next(iter(fastembed_params))  # "fast-bge-small-en"

    # Создаём коллекцию с векторным индексом.
    # vectors_config — словарь {имя_вектора: VectorParams}, описывает размерность и метрику.
    client.create_collection(
        collection_name=COLLECTION_NAME,
        vectors_config=fastembed_params,
    )
    print(f"Коллекция '{COLLECTION_NAME}' создана\n")

    print("Добавление документов...")
    # upsert — добавляет точки или обновляет существующие (по id).
    # points — список PointStruct, каждый описывает один документ:
    #   id      — уникальный идентификатор точки
    #   vector  — словарь {имя_вектора: Document}, где Document — это «сырой» текст;
    #             fastembed автоматически превратит его в числовой вектор при записи
    #   payload — произвольные метаданные, которые хранятся рядом с вектором
    #             и возвращаются при поиске; здесь храним сам текст, чтобы вывести его в результатах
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

    print(f"Запрос: '{QUERY_TEXT}'")
    # query_points — семантический поиск по векторному индексу.
    #   query        — Document с текстом запроса; fastembed сконвертирует его в вектор на лету
    #   using        — имя вектора, по которому ищем (должно совпадать с тем, что задали при создании коллекции)
    #   limit        — максимальное число результатов
    #   with_payload — вернуть метаданные (payload) вместе с результатами; без этого флага payload будет None
    response = client.query_points(
        collection_name=COLLECTION_NAME,
        query=models.Document(text=QUERY_TEXT, model=client.embedding_model_name),
        using=vector_name,
        limit=3,
        with_payload=True,
    )

    # response.points — список ScoredPoint, отсортированный по убыванию score (косинусное сходство 0..1)
    print("\nРезультаты поиска:")
    for i, point in enumerate(response.points, 1):
        text = point.payload.get("text", "")
        print(f"  {i}. [{point.score:.4f}] {text}")

    print("\n=== Готово ===")


if __name__ == "__main__":
    run()
