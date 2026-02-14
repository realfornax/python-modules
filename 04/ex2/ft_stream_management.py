import sys


def stream_management() -> None:
    print("=== CYBER ARCHIVES - COMMUNICATION SYSTEM ===\n")
    print("Input Stream active. Enter archivist ID:")
    archivist = sys.stdin
    for line in archivist:
        print(line)
        pass
    print("Input Stream active. Enter status report:")


if __name__ == "__main__":
    stream_management()
