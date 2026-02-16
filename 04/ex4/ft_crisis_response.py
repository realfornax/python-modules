def crisis_response() -> None:
    print("=== CYBER ARCHIVES - CRISIS RESPONSE SYSTEM ===\n")
    file_list = [
        'lost_archive.txt', 'classified_vault.txt', 'standard_archive.txt'
    ]
    for filename in file_list:
        try:
            with open(filename, 'r') as file:
                data = file.read()
                print(f"ROUTINE ACCESS: Attempting access to '{filename}'...")
                print(f"SUCCESS: Archive recovered - ``{data}''")
                print("STATUS: Normal operations resumed\n")
        except FileNotFoundError:
            print(f"CRISIS ALERT: Attempting access to '{filename}'...")
            print("RESPONSE: Archive not found in storage matrix")
            print("STATUS: Crisis handled, system stable\n")
        except PermissionError:
            print(f"CRISIS ALERT: Attempting access to '{filename}'...")
            print("RESPONSE: Security protocols deny access")
            print("STATUS: Crisis handled, security maintained\n")
        except Exception as e:
            print("ERROR:", e)
        finally:
            print("All crisis scenarios handled successfully. Archives secure")


if __name__ == "__main__":
    crisis_response()
