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
            print(f"File '{filename}' closed.\n")

        except Exception as e:
            sys.stderr.write(f"[STDERR] Error opening file '{filename}': {e}")
            sys.stderr.flush()
            return
        print("Transform data:")
        print("---\n")
        lines: list[str] = content.strip().split("\n")
        newlines: list[str] = [line + "#" for line in lines]
        new_content: str = "\n".join(newlines)
        print(new_content)
        print("\n---")
        sys.stdout.write("Enter new file name (or empty): ")
        sys.stdout.flush()
        newfile_name: str = sys.stdin.readline().strip()
        if newfile_name == "":
            print("Not saving data.")
        else:
            print(f"Saving data to ’{newfile_name}’")
            try:
                newf: IO = open(newfile_name, "w")
                newf.write(new_content)
                newf.close()
                print(f"Data saved in file '{newfile_name}'.")
            except Exception as e:
                sys.stderr.write(
                        f"[STDERR] Error opening file ’{newfile_name}’: {e}"
                        )
                sys.stderr.flush()
                print("Data not saved.")


if __name__ == "__main__":
    main()
