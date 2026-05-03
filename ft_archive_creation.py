import sys
from typing import IO


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: ft_archive_creation.py <file>")
        return
    else:
        filename: str = sys.argv[1]
        print("=== Cyber Archives Recovery & Preservation ===")
        print(f"Accessing file ’{filename}’")
        try:
            f: IO = open(filename, "r")
            content: str = f.read()
            f.close()
            print("---\n")
            print(content)
            print("---")
            print(f"File '{filename}' closed.")

        except Exception as e:
            print(f"Error opening file '{filename}': {e}")
            return
        print("Transform data:")
        print("---\n")
        lines: list[str] = content.strip().split("\n")
        newlines: list[str] = [line + "#" for line in lines]
        new_content: str = "\n".join(newlines)
        print(new_content)
        print("\n---")
        newfile_name: str = input("Enter new file name (or empty): ")
        if newfile_name == "":
            print("Not saving data.")
        else:
            try:
                newf: IO = open(newfile_name, "w")
                newf.write(new_content)
                newf.close()
                print(f"Data saved in file '{newfile_name}'.")
            except Exception as e:
                print(f"Error opening file ’{newfile_name}’: {e}")


if __name__ == "__main__":
    main()
