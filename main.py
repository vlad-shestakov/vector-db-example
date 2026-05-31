
APP_VERSION = "1.01 (31.05.2026)"
APP_NAME = "Vector DB example application"

if __name__ == "__main__":
    print(f"{APP_NAME}, версия {APP_VERSION}")
    print()

    from examples.run_example_qdrant import run as run_qdrant
    # run_qdrant()

    # print()

    from examples.run_example_qdrant_cyrillic import run as run_qdrant_cyrillic
    run_qdrant_cyrillic()