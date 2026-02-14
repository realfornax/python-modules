def archive_creation() -> None:
    print("=== CYBER ARCHIVES - PRESERVATION SYSTEM ===\n")
    print("Initializing new storage unit: new_discovery.txt")
    file = None
    try:
        file = open("new_discovery.txt", 'w')
        print("Storage unit created successfully...\n")
        print("Inscribing preservation data...")
        preservation_data = [
            "[ENTRY 001] New quantum algorithm discovered\n",
            "[ENTRY 002] Efficiency increased by 347%\n",
            "[ENTRY 003] Archived by Data Archivist trainee\n"
        ]
        for line in preservation_data:
            file.write(line)
            print(line, end="")
    except IOError:
        print("ERROR: Storage could not be created.")
    except Exception as e:
        print("ERROR:", e)
    finally:
        if file is not None:
            file.close()
            print("\nData inscription complete. Storage unit sealed")
            print("Archive 'new_discovery.txt' ready for long-term "
                  "preservation")


if __name__ == "__main__":
    archive_creation()
