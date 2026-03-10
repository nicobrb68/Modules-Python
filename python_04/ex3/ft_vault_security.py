

def main() -> None:

    print("=== CYBER ARCHIVES - VAULT SECURITY SYSTEM ===\n")

    try:
        print("Initiating secure vault access...")
        with open("classified_data.txt", "r") as fd:
            print("Vault connection established with failsafe protocols\n")
            print("SECURE EXTRACTION:")
            print(fd.read())

        with open("security_protocols.txt", "w") as fd2:
            print("\nSECURE PRESERVATION:")
            data: str = "[CLASSIFIED] New security protocols archived"
            fd2.write(data)
            print(data)
    except PermissionError as e:
        print(f"ERROR: {e}")
    except IsADirectoryError as e:
        print(f"ERROR: {e}")
    except OSError as e:
        print(f"ERROR SYSTEM: {e}")
    finally:
        print("Vault automatically sealed upon completion")
        print("\nAll vault operations completed with maximum security.")


if __name__ == "__main__":
    main()
