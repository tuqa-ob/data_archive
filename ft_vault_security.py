def secure_archive(filename: str, action: str,
                   content: str = "") -> tuple[bool, str]:
    try:
        if action == "read":
            with open(filename, "r") as f:
                data: str = f.read()
            return True, data
        elif action == "write":
            with open(filename, "w") as f:
                f.write(content)
            return True, "Content successfully written to file"
        else:
            return False, "Invalid action"
    except Exception as e:
        return False, str(e)


if __name__ == "__main__":
    print("=== Cyber Archives Security ===\n")
    print("Using ’secure_archive’ to read from a nonexistent file:")
    print(secure_archive("not_existing_file.txt", "read"), "\n")
    print("Using ’secure_archive’ to read from an inaccessible file:")
    print(secure_archive("etc/master.passwd", "read"), "\n")
    print("Using ’secure_archive’ to read from a regular file:")
    print(secure_archive("ancient_fragment.txt", "read"), "\n")
    print("Using ’secure_archive’ to write previous content to a new file:")
    content: str = (
            "[FRAGMENT 001] Digital preservation protocols established 2087\n"
            "[FRAGMENT 002] Knowledge must survive the entropy wars\n"
            "[FRAGMENT 003] Every byte saved is a victory against oblivion\n")
    print(secure_archive("newfile.txt", "write", content), "\n")
