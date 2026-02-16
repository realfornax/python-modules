def archive_creation() -> None:
    print("=== CYBER ARCHIVES - PRESERVATION SYSTEM ===\n")
    file = None
    try:
        filename = "new_discovery.txt"
        print(f"Initializing new storage unit: {filename}")
        file = open(filename, 'w')
        print("Storage unit created successfully...\n")
        print("Inscribing preservation data...")
        data_list = [
            "[ENTRY 001] New quantum algorithm discovered\n",
            "[ENTRY 002] Efficiency increased by 347%\n",
            "[ENTRY 003] Archived by Data Archivist trainee\n"
        ]
        for line in data_list:
            file.write(line)
            print(line, end="")
    except FileNotFoundError:
        print("ERROR: Storage vault not found.")
    except PermissionError:
        print("ERROR: Permission error.")
    except Exception:
        print("ERROR: Storage could not be created.")
    finally:
        if file is not None:
            file.close()
            print("\nData inscription complete. Storage unit sealed")
            print("Archive 'new_discovery.txt' ready for long-term "
                  "preservation")


if __name__ == "__main__":
    archive_creation()
