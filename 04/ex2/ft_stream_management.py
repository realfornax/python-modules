from sys import stdout, stderr


def stream_management() -> None:
    print("=== CYBER ARCHIVES - COMMUNICATION SYSTEM ===\n")
    archivist = input("Input Stream active. Enter archivist ID: ")
    status = input("Input Stream active. Enter status report: ")

    print(f"\n[STANDARD] Archive status from {archivist}: {status}",
          file=stdout)
    print("[ALERT] System diagnostic: Communication channels verified",
          file=stderr)
    print("[STANDARD] Data transmission complete", file=stdout)
    print("\nThree-channel communication test successful.")


if __name__ == "__main__":
    stream_management()
