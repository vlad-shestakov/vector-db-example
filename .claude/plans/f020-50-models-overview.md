# План: Обзор моделей Qdrant/fastembed

## Контекст

Проект использует Qdrant как векторную БД с библиотекой fastembed для вычисления эмбеддингов.
Сейчас задействованы две модели: `BAAI/bge-small-en` (английский) и `intfloat/multilingual-e5-large` (мультиязычный).
Цель — создать справочный документ `res/qdrant_models_overview.md` с полной таблицей всех 30 поддерживаемых fastembed моделей:
поддерживаемые языки, размер в памяти, размерность векторов, ссылки на HuggingFace, рекомендации по применению.

## Что создаётся

Один файл: `res/qdrant_models_overview.md`

## Структура документа

### 1. Вводная секция
- Что такое fastembed и почему он используется в Qdrant
- Ссылки: https://github.com/qdrant/fastembed | https://qdrant.tech/documentation/

### 2. Сводная таблица всех 30 моделей

Колонки:
| Модель | Размерность | Размер (GB) | Языки | Контекст (токены) | Лицензия | HuggingFace |

### 3. Секция: Модели только для английского (13 моделей)

**BAAI/bge-* серия:**
- `BAAI/bge-small-en` — 384d, 0.13 GB, EN, 512 tokens, MIT → https://huggingface.co/BAAI/bge-small-en
- `BAAI/bge-small-en-v1.5` — 384d, 0.067 GB, EN, 512 tokens, MIT → https://huggingface.co/BAAI/bge-small-en-v1.5
- `BAAI/bge-base-en` — 768d, 0.42 GB, EN, 512 tokens, MIT → https://huggingface.co/BAAI/bge-base-en
- `BAAI/bge-base-en-v1.5` — 768d, 0.21 GB, EN, 512 tokens, MIT → https://huggingface.co/BAAI/bge-base-en-v1.5
- `BAAI/bge-large-en-v1.5` — 1024d, 1.20 GB, EN, 512 tokens, MIT → https://huggingface.co/BAAI/bge-large-en-v1.5

**Snowflake Arctic Embed серия:**
- `snowflake-arctic-embed-xs` — 384d, 0.09 GB, EN, 512 tokens, Apache 2.0
- `snowflake-arctic-embed-s` — 384d, 0.13 GB, EN, 512 tokens, Apache 2.0
- `snowflake-arctic-embed-m` — 768d, 0.43 GB, EN, 512 tokens, Apache 2.0
- `snowflake-arctic-embed-m-long` — 768d, 0.54 GB, EN, **2048 tokens**, Apache 2.0
- `snowflake-arctic-embed-l` — 1024d, 1.02 GB, EN, 512 tokens, Apache 2.0

**Другие English-only:**
- `sentence-transformers/all-MiniLM-L6-v2` — 384d, 0.09 GB, EN, 256 tokens, Apache 2.0
- `thenlper/gte-base` — 768d, 0.44 GB, EN, 512 tokens, MIT
- `thenlper/gte-large` — 1024d, 1.20 GB, EN, 512 tokens, MIT
- `mixedbread-ai/mxbai-embed-large-v1` — 1024d, 0.64 GB, EN, 512 tokens, Apache 2.0
- `nomic-ai/nomic-embed-text-v1` — 768d, 0.52 GB, EN, **8192 tokens**, Apache 2.0
- `nomic-ai/nomic-embed-text-v1.5` — 768d, 0.52 GB, EN, **8192 tokens**, Apache 2.0
- `nomic-ai/nomic-embed-text-v1.5-Q` (квантизованная) — 768d, 0.13 GB, EN, **8192 tokens**, Apache 2.0

**Jina English:**
- `jinaai/jina-embeddings-v2-small-en` — 512d, 0.12 GB, EN, **8192 tokens**, Apache 2.0
- `jinaai/jina-embeddings-v2-base-en` — 768d, 0.52 GB, EN, **8192 tokens**, Apache 2.0

### 4. Секция: Специализированные языковые модели

- `BAAI/bge-small-zh-v1.5` — 512d, 0.09 GB, **Chinese**, 512 tokens, MIT
- `jinaai/jina-embeddings-v2-base-de` — 768d, 0.32 GB, **German + EN**, 8192 tokens, Apache 2.0
- `jinaai/jina-embeddings-v2-base-zh` — 768d, 0.64 GB, **Chinese + EN**, 8192 tokens, Apache 2.0
- `jinaai/jina-embeddings-v2-base-es` — 768d, 0.64 GB, **Spanish + EN**, 8192 tokens, Apache 2.0
- `jinaai/jina-embeddings-v2-base-code` — 768d, 0.64 GB, EN + **30 языков программирования**, 8192 tokens, Apache 2.0

### 5. Секция: Мультиязычные модели (топ для русского/кириллицы)

- `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2` — 384d, 0.22 GB, **~50 языков**, 512 tokens, Apache 2.0
  → https://huggingface.co/sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2
- `sentence-transformers/paraphrase-multilingual-mpnet-base-v2` — 768d, 1.00 GB, **~50 языков**, 384 tokens, Apache 2.0
  → https://huggingface.co/sentence-transformers/paraphrase-multilingual-mpnet-base-v2
- `intfloat/multilingual-e5-large` — 1024d, **2.24 GB**, **~100 языков**, 512 tokens, MIT ← используется в проекте
  → https://huggingface.co/intfloat/multilingual-e5-large
- `jinaai/jina-embeddings-v3` — 1024d, **2.29 GB**, **~100 языков**, 8192 tokens, CC-BY-NC-4.0
  → https://huggingface.co/jinaai/jina-embeddings-v3

### 6. Секция: Мультимодальные модели (текст + изображение)

- `Qdrant/clip-ViT-B-32-text` — 512d, 0.25 GB, EN, 77 tokens, MIT
- `jinaai/jina-clip-v1` — 768d, 0.55 GB, EN, MIT

### 7. Рекомендации по выбору модели

| Сценарий | Рекомендуемая модель | Почему |
|---|---|---|
| Только английский, экономия памяти | `BAAI/bge-small-en-v1.5` (67 MB) | Минимальный размер |
| Только английский, качество | `BAAI/bge-large-en-v1.5` (1.2 GB) | Лучшее качество для EN |
| Русский + английский | `intfloat/multilingual-e5-large` (2.24 GB) | Уже в проекте, 100 языков |
| Русский + экономия памяти | `paraphrase-multilingual-MiniLM-L12-v2` (220 MB) | 50 языков, легковесная |
| Длинные документы | `nomic-embed-text-v1.5` (8192 токенов) | Максимальный контекст |
| Код + текст | `jina-embeddings-v2-base-code` | 30 языков программирования |

## Файлы для изменения

- **Создать**: `res/qdrant_models_overview.md` — справочный документ

## Источники данных

Все данные извлечены из установленного пакета fastembed:
- `.venv/Lib/site-packages/fastembed/text/onnx_embedding.py`
- `.venv/Lib/site-packages/fastembed/text/pooled_embedding.py`
- `.venv/Lib/site-packages/fastembed/text/pooled_normalized_embedding.py`
- `.venv/Lib/site-packages/fastembed/text/clip_embedding.py`
- `.venv/Lib/site-packages/fastembed/text/multitask_embedding.py`

Внешние ссылки для документа:
- Qdrant docs: https://qdrant.tech/documentation/
- FastEmbed GitHub: https://github.com/qdrant/fastembed
- FastEmbed supported models: https://qdrant.github.io/fastembed/examples/Supported_Models/
- HuggingFace BAAI: https://huggingface.co/BAAI
- HuggingFace intfloat: https://huggingface.co/intfloat

## Проверка

После создания файла:
1. Открыть `res/qdrant_models_overview.md` в VSCode — убедиться что таблицы рендерятся корректно
2. Проверить все ссылки на HuggingFace открываются (хотя бы несколько)
3. Убедиться что модели из проекта (`bge-small-en`, `multilingual-e5-large`) присутствуют и корректно описаны
