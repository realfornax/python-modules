def ancient_text() -> None:
    print("=== CYBER ARCHIVES - DATA RECOVERY SYSTEM ===\n")
    file = None
    try:
        filename = "ancient_fragment.txt"
        print(f"Accessing Storage Vault: {filename}")
        file = open(filename, 'r')
        print("Connection established...\n")
        print("RECOVERED DATA:")
        data = file.read()
        print(data)
    except FileNotFoundError:
        print("ERROR: Storage vault not found.")
    except PermissionError:
        print("ERROR: Permission error.")
    except Exception as e:
        print("ERROR:", e)
    finally:
        if file is not None:
            file.close()
            print("\nData recovery complete. Storage unit disconnected.")


if __name__ == "__main__":
    ancient_text()
