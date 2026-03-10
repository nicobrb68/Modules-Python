
def crisis(file: str):

    if "standard" in file:
        print(f"ROUTINE ACCESS: Attempting access to '{file}'...")
    else:
        print(f"CRISIS ALERT: Attempting access to '{file}'...")

    message: str = "STATUS: Normal operations resumed\n"
    try:
        with open(file, "r") as fd:
            content: str = fd.read()
            print((f"SUCCESS: Archive recovered - '{content}'"))
    except FileNotFoundError:
        print("RESPONSE: Archive not found in storage matrix")
        message = "STATUS: Crisis handled, system stable\n"
    except PermissionError:
        print("RESPONSE: Security protocols deny access")
        message = "STATUS: Crisis handled, security maintained\n"
    except Exception as e:
        print(f"RESPONSE: An Error has occured {e}")
        message = "STATUS: Crisis handled, System preserved\n"
    finally:
        print(f"{message}")


def main() -> None:

    print("=== CYBER ARCHIVES - CRISIS RESPONSE SYSTEM ===\n")

    crisis("lost_archive.txt")

    crisis("classified_vault.txt")

    crisis("standard_archive.txt")

    print("All crisis scenarios handled successfully. Archives secure.")


if __name__ == "__main__":
    main()
