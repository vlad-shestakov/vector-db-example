# Обзор моделей fastembed для Qdrant

## Что такое fastembed

[fastembed](https://github.com/qdrant/fastembed) — лёгкая Python-библиотека от Qdrant для вычисления эмбеддингов без тяжёлых зависимостей (PyTorch/TensorFlow). Использует ONNX Runtime для быстрого CPU-инференса. Поддерживает ~30 текстовых моделей и несколько мультимодальных.

**Документация Qdrant:** https://qdrant.tech/documentation/  
**Поддерживаемые модели:** https://qdrant.github.io/fastembed/examples/Supported_Models/

---

## Сводная таблица всех моделей

| Модель | Размерность | Размер (GB) | Языки | Контекст (токены) | Лицензия |
|--------|-------------|-------------|-------|-------------------|----------|
| `BAAI/bge-small-en` | 384 | 0.13 | EN | 512 | MIT |
| `BAAI/bge-small-en-v1.5` | 384 | 0.067 | EN | 512 | MIT |
| `BAAI/bge-base-en` | 768 | 0.42 | EN | 512 | MIT |
| `BAAI/bge-base-en-v1.5` | 768 | 0.21 | EN | 512 | MIT |
| `BAAI/bge-large-en-v1.5` | 1024 | 1.20 | EN | 512 | MIT |
| `snowflake-arctic-embed-xs` | 384 | 0.09 | EN | 512 | Apache 2.0 |
| `snowflake-arctic-embed-s` | 384 | 0.13 | EN | 512 | Apache 2.0 |
| `snowflake-arctic-embed-m` | 768 | 0.43 | EN | 512 | Apache 2.0 |
| `snowflake-arctic-embed-m-long` | 768 | 0.54 | EN | **2048** | Apache 2.0 |
| `snowflake-arctic-embed-l` | 1024 | 1.02 | EN | 512 | Apache 2.0 |
| `sentence-transformers/all-MiniLM-L6-v2` | 384 | 0.09 | EN | 256 | Apache 2.0 |
| `thenlper/gte-base` | 768 | 0.44 | EN | 512 | MIT |
| `thenlper/gte-large` | 1024 | 1.20 | EN | 512 | MIT |
| `mixedbread-ai/mxbai-embed-large-v1` | 1024 | 0.64 | EN | 512 | Apache 2.0 |
| `nomic-ai/nomic-embed-text-v1` | 768 | 0.52 | EN | **8192** | Apache 2.0 |
| `nomic-ai/nomic-embed-text-v1.5` | 768 | 0.52 | EN | **8192** | Apache 2.0 |
| `nomic-ai/nomic-embed-text-v1.5-Q` | 768 | 0.13 | EN | **8192** | Apache 2.0 |
| `jinaai/jina-embeddings-v2-small-en` | 512 | 0.12 | EN | **8192** | Apache 2.0 |
| `jinaai/jina-embeddings-v2-base-en` | 768 | 0.52 | EN | **8192** | Apache 2.0 |
| `BAAI/bge-small-zh-v1.5` | 512 | 0.09 | ZH | 512 | MIT |
| `jinaai/jina-embeddings-v2-base-de` | 768 | 0.32 | DE + EN | **8192** | Apache 2.0 |
| `jinaai/jina-embeddings-v2-base-zh` | 768 | 0.64 | ZH + EN | **8192** | Apache 2.0 |
| `jinaai/jina-embeddings-v2-base-es` | 768 | 0.64 | ES + EN | **8192** | Apache 2.0 |
| `jinaai/jina-embeddings-v2-base-code` | 768 | 0.64 | EN + 30 PL | **8192** | Apache 2.0 |
| `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2` | 384 | 0.22 | ~50 языков | 512 | Apache 2.0 |
| `sentence-transformers/paraphrase-multilingual-mpnet-base-v2` | 768 | 1.00 | ~50 языков | 384 | Apache 2.0 |
| `intfloat/multilingual-e5-large` | 1024 | 2.24 | ~100 языков | 512 | MIT |
| `jinaai/jina-embeddings-v3` | 1024 | 2.29 | ~100 языков | **8192** | CC-BY-NC-4.0 |
| `Qdrant/clip-ViT-B-32-text` | 512 | 0.25 | EN | 77 | MIT |
| `jinaai/jina-clip-v1` | 768 | 0.55 | EN | — | MIT |

---

## Модели только для английского языка

### BAAI/bge-* серия

Серия от Beijing Academy of Artificial Intelligence. Хорошее качество, компактный размер, MIT лицензия.

- **`BAAI/bge-small-en`** — 384d, 0.13 GB, 512 токенов, MIT  
  → https://huggingface.co/BAAI/bge-small-en  
  *Используется в проекте для английских коллекций.*

- **`BAAI/bge-small-en-v1.5`** — 384d, 0.067 GB, 512 токенов, MIT  
  → https://huggingface.co/BAAI/bge-small-en-v1.5  
  *Самая компактная модель (67 MB). Улучшенная версия bge-small-en.*

- **`BAAI/bge-base-en`** — 768d, 0.42 GB, 512 токенов, MIT  
  → https://huggingface.co/BAAI/bge-base-en

- **`BAAI/bge-base-en-v1.5`** — 768d, 0.21 GB, 512 токенов, MIT  
  → https://huggingface.co/BAAI/bge-base-en-v1.5

- **`BAAI/bge-large-en-v1.5`** — 1024d, 1.20 GB, 512 токенов, MIT  
  → https://huggingface.co/BAAI/bge-large-en-v1.5  
  *Лучшее качество в серии для английского.*

### Snowflake Arctic Embed серия

Серия от Snowflake. Apache 2.0, коммерческое использование разрешено.

- **`snowflake-arctic-embed-xs`** — 384d, 0.09 GB, 512 токенов
- **`snowflake-arctic-embed-s`** — 384d, 0.13 GB, 512 токенов
- **`snowflake-arctic-embed-m`** — 768d, 0.43 GB, 512 токенов
- **`snowflake-arctic-embed-m-long`** — 768d, 0.54 GB, **2048 токенов** ← увеличенный контекст
- **`snowflake-arctic-embed-l`** — 1024d, 1.02 GB, 512 токенов

### Другие English-only модели

- **`sentence-transformers/all-MiniLM-L6-v2`** — 384d, 0.09 GB, 256 токенов, Apache 2.0  
  → https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2  
  *Классика sentence-transformers, очень популярная.*

- **`thenlper/gte-base`** — 768d, 0.44 GB, 512 токенов, MIT

- **`thenlper/gte-large`** — 1024d, 1.20 GB, 512 токенов, MIT

- **`mixedbread-ai/mxbai-embed-large-v1`** — 1024d, 0.64 GB, 512 токенов, Apache 2.0

- **`nomic-ai/nomic-embed-text-v1`** — 768d, 0.52 GB, **8192 токенов**, Apache 2.0  
  *Максимальный контекст среди English-only моделей.*

- **`nomic-ai/nomic-embed-text-v1.5`** — 768d, 0.52 GB, **8192 токенов**, Apache 2.0

- **`nomic-ai/nomic-embed-text-v1.5-Q`** — 768d, 0.13 GB, **8192 токенов**, Apache 2.0  
  *Квантизованная версия: 8192 токенов при весе всего 130 MB.*

### Jina English серия

- **`jinaai/jina-embeddings-v2-small-en`** — 512d, 0.12 GB, **8192 токенов**, Apache 2.0

- **`jinaai/jina-embeddings-v2-base-en`** — 768d, 0.52 GB, **8192 токенов**, Apache 2.0

---

## Специализированные языковые модели

Модели оптимизированы для конкретного языка + английский.

- **`BAAI/bge-small-zh-v1.5`** — 512d, 0.09 GB, **Китайский**, 512 токенов, MIT  
  → https://huggingface.co/BAAI/bge-small-zh-v1.5

- **`jinaai/jina-embeddings-v2-base-de`** — 768d, 0.32 GB, **Немецкий + EN**, 8192 токенов, Apache 2.0

- **`jinaai/jina-embeddings-v2-base-zh`** — 768d, 0.64 GB, **Китайский + EN**, 8192 токенов, Apache 2.0

- **`jinaai/jina-embeddings-v2-base-es`** — 768d, 0.64 GB, **Испанский + EN**, 8192 токенов, Apache 2.0

- **`jinaai/jina-embeddings-v2-base-code`** — 768d, 0.64 GB, EN + **30 языков программирования**, 8192 токенов, Apache 2.0  
  *Python, Java, JavaScript, C/C++, Go, Ruby и др. Идеально для поиска по коду.*

---

## Мультиязычные модели

Лучший выбор для русского языка и кириллицы.

- **`sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2`** — 384d, 0.22 GB, **~50 языков**, 512 токенов, Apache 2.0  
  → https://huggingface.co/sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2  
  *Лёгкая мультиязычная модель. Хороший выбор при ограничении памяти.*

- **`sentence-transformers/paraphrase-multilingual-mpnet-base-v2`** — 768d, 1.00 GB, **~50 языков**, 384 токенов, Apache 2.0  
  → https://huggingface.co/sentence-transformers/paraphrase-multilingual-mpnet-base-v2  
  *Более качественная версия, но контекст ограничен 384 токенами.*

- **`intfloat/multilingual-e5-large`** — 1024d, **2.24 GB**, **~100 языков**, 512 токенов, MIT  
  → https://huggingface.co/intfloat/multilingual-e5-large  
  ***Используется в проекте** для кириллических коллекций. Лучшее качество мультиязычного поиска.*

- **`jinaai/jina-embeddings-v3`** — 1024d, **2.29 GB**, **~100 языков**, **8192 токенов**, CC-BY-NC-4.0  
  → https://huggingface.co/jinaai/jina-embeddings-v3  
  *Максимальный контекст среди мультиязычных моделей. Лицензия CC-BY-NC-4.0 — только некоммерческое использование.*

---

## Мультимодальные модели (текст + изображение)

Позволяют искать изображения по текстовому запросу и наоборот.

- **`Qdrant/clip-ViT-B-32-text`** — 512d, 0.25 GB, EN, 77 токенов, MIT  
  *Текстовая часть модели CLIP. Используется совместно с визуальной частью.*

- **`jinaai/jina-clip-v1`** — 768d, 0.55 GB, EN, MIT  
  *Улучшенная CLIP-модель от Jina AI.*

---

## Рекомендации по выбору модели

| Сценарий | Рекомендуемая модель | Размер | Почему |
|----------|---------------------|--------|--------|
| Только английский, экономия памяти | `BAAI/bge-small-en-v1.5` | 67 MB | Минимальный размер, хорошее качество |
| Только английский, качество | `BAAI/bge-large-en-v1.5` | 1.2 GB | Лучшее качество для EN |
| Английский, длинные документы | `nomic-embed-text-v1.5-Q` | 130 MB | 8192 токенов, квантизованная |
| Русский + английский | `intfloat/multilingual-e5-large` | 2.24 GB | Уже в проекте, ~100 языков |
| Русский + экономия памяти | `paraphrase-multilingual-MiniLM-L12-v2` | 220 MB | ~50 языков, лёгкая |
| Длинные мультиязычные документы | `jinaai/jina-embeddings-v3` | 2.29 GB | 8192 токенов, 100 языков |
| Поиск по коду | `jina-embeddings-v2-base-code` | 0.64 GB | 30 языков программирования |
| Текст + изображение | `jinaai/jina-clip-v1` | 0.55 GB | Мультимодальный поиск |

---

## Модели, используемые в проекте

| Коллекция | Модель | Размерность |
|-----------|--------|-------------|
| Английские тексты | `BAAI/bge-small-en` | 384 |
| Кириллические тексты | `intfloat/multilingual-e5-large` | 1024 |
