

def main() -> None:

    print("=== CYBER ARCHIVES - PRESERVATION SYSTEM ===\n")
    filename: str = "new_discovery.txt"
    data: str = """[ENTRY 001] New quantum algorithm discovered
[ENTRY 002] Efficiency increased by 347%
[ENTRY 003] Archived by Data Archivist trainee"""
    try:
        print(f"Initializing new storage unit: {filename}")
        with open(filename, "w") as fd:
            print("Storage unit created successfully...")
            print("\nInscribing preservation data...")
            fd.write(data)
            print(data)
            print("\nData inscription complete. Storage unit sealed.")
            print(f"Archive '{filename}' ready for long-term preservation.")
    except PermissionError as e:
        print(f"ERROR: {e}")
    except IsADirectoryError as e:
        print(f"ERROR: {e}")
    except OSError as e:
        print(f"ERROR SYSTEM: {e}")


if __name__ == "__main__":
    main()
