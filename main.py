
APP_VERSION = "1.00.01 (23.05.2026)"
APP_NAME = "Sample application"

if __name__ == "__main__":
    print(f"{APP_NAME}, версия {APP_VERSION}")
    print()

    from examples.run_example_qdrant import run as run_qdrant
    run_qdrant()