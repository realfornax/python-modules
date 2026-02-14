def ancient_text() -> None:
    print("=== CYBER ARCHIVES - DATA RECOVERY SYSTEM ===\n")
    print("Accessing Storage Vault: ancient_fragment.txt")
    file = None
    try:
        file = open('ancient_fragment.txt', 'r')
        print("Connection established...\n")
        print("RECOVERED DATA:")
        read = file.read()
        print(read)
        file.close()
    except FileNotFoundError:
        print("ERROR: Storage vault not found.")
    except Exception as e:
        print("ERROR:", e)
    finally:
        if file is not None:
            file.close()
            print("\nData recovery complete. Storage unit disconnected.")


if __name__ == "__main__":
    ancient_text()
