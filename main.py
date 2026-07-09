import argparse
import asyncio
import logging
import shutil
from pathlib import Path


logging.basicConfig(
    filename="errors.log",
    level=logging.ERROR,
    format="%(asctime)s - %(levelname)s - %(message)s",
)


async def copy_file(file_path: Path, output_folder: Path):
    """
    Copy file into folder according to its extension.
    """

    try:
        extension = file_path.suffix.lower().replace(".", "")

        if not extension:
            extension = "no_extension"

        destination = output_folder / extension
        destination.mkdir(parents=True, exist_ok=True)

        destination_file = destination / file_path.name

        await asyncio.to_thread(shutil.copy2, file_path, destination_file)

    except Exception as error:
        logging.error(f"Error copying {file_path}: {error}")


async def read_folder(source_folder: Path, output_folder: Path):
    """
    Recursively read folders and copy files asynchronously.
    """

    tasks = []

    try:
        for item in source_folder.iterdir():

            if item.is_dir():
                tasks.append(read_folder(item, output_folder))

            elif item.is_file():
                tasks.append(copy_file(item, output_folder))

        if tasks:
            await asyncio.gather(*tasks)

    except Exception as error:
        logging.error(f"Error reading {source_folder}: {error}")


def parse_arguments():
    parser = argparse.ArgumentParser(
        description="Asynchronous file sorter by extension."
    )

    parser.add_argument(
        "source",
        help="Source folder"
    )

    parser.add_argument(
        "output",
        help="Output folder"
    )

    args = parser.parse_args()

    source = Path(args.source)
    output = Path(args.output)

    if not source.exists():
        parser.error("Source folder does not exist.")

    if not source.is_dir():
        parser.error("Source path is not a directory.")

    return source, output


async def main():
    source, output = parse_arguments()

    output.mkdir(parents=True, exist_ok=True)

    await read_folder(source, output)

    print("Sorting completed successfully.")


if __name__ == "__main__":
    asyncio.run(main())