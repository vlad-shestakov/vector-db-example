-- SqlLog Fruits EN.RU.sql
--   D:\R_STUDIO\PRG\python\2026-05-31-vector-db\vector-db\res\SqlLog Fruits EN.RU.sql

------------------------------------------------------------
-- D:\R_STUDIO\PRG\python\2026-05-31-vector-db\vector-db\db\qdrant\meta.json
	fruits
	fruits_cyrillic
	
{
    "collections": {
        "fruits": {
            "vectors": {
                "fast-bge-small-en": {
                    "size": 384,
                    "distance": "Cosine",
                    "hnsw_config": null,
                    "quantization_config": null,
                    "on_disk": null,
                    "datatype": null,
                    "multivector_config": null
                }
            },
            "shard_number": null,
            "sharding_method": null,
            "replication_factor": null,
            "write_consistency_factor": null,
            "on_disk_payload": null,
            "hnsw_config": null,
            "wal_config": null,
            "optimizers_config": null,
            "quantization_config": null,
            "sparse_vectors": null,
            "strict_mode_config": null,
            "metadata": null
        },
        "fruits_cyrillic": {
            "vectors": {
                "fast-multilingual-e5-large": {
                    "size": 1024,
                    "distance": "Cosine",
                    "hnsw_config": null,
                    "quantization_config": null,
                    "on_disk": null,
                    "datatype": null,
                    "multivector_config": null
                }
            },
            "shard_number": null,
            "sharding_method": null,
            "replication_factor": null,
            "write_consistency_factor": null,
            "on_disk_payload": null,
            "hnsw_config": null,
            "wal_config": null,
            "optimizers_config": null,
            "quantization_config": null,
            "sparse_vectors": null,
            "strict_mode_config": null,
            "metadata": null
        }
    },
    "aliases": {}
}

------------------------------------------------------------
-- Fruits EN
--  D:\R_STUDIO\PRG\python\2026-05-31-vector-db\vector-db\db\qdrant\collection\fruits\storage.sqlite
select * 
  from points;
  
/*
|id      |point                         |
|--------|------------------------------|
|gARLAS4=|[BLOB[�\u0004��\u000e\u0000...|
|gARLAi4=|...
|gARLAy4=|...
|gARLBC4=|...
|gARLBS4=|...
*/
 
 
------------------------------------------------------------
 
-- Fruits RU
--  D:\R_STUDIO\PRG\python\2026-05-31-vector-db\vector-db\db\qdrant\collection\fruits\storage.sqlite
select * 
  from points;
  
/*
|id      |point                         |
|--------|------------------------------|
|gARLAS4=|    %        qdrant_clien...  |
|gARLAi4=|...
|gARLAy4=|...
|gARLBC4=|...
|gARLBS4=|...
|gARLBi4=|...
*/
 
------------------------------------------------------------

