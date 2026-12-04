"""Create the output directory and write the fixed entry line to disk."""

import os


LINE = "Patch 2.0: Fixed the bug where Mondays loaded before coffee; gravity still not optional."


def main() -> None:
    output_directory = "/output"
    os.makedirs(output_directory, exist_ok=True)
    output_path = os.path.join(output_directory, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as output_file:
        output_file.write(LINE + "\n")


if __name__ == "__main__":
    main()
