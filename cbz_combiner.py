#!/usr/bin/env python3
"""
CBZ Combiner - Combine multiple CBZ chapter files into book collections

This script combines multiple CBZ (Comic Book Archive) files into larger
book collections based on a grouping configuration file.
"""

import argparse
import os
import sys
import zipfile
from pathlib import Path
from typing import List, Tuple


def parse_range(range_str: str) -> Tuple[int, int]:
    """
    Parse a range string like '1-7' into start and end integers.

    Args:
        range_str: String in format 'start-end' (e.g., '1-7')

    Returns:
        Tuple of (start, end) integers

    Raises:
        ValueError: If the range format is invalid
    """
    try:
        start, end = range_str.strip().split('-')
        return int(start), int(end)
    except ValueError:
        raise ValueError(f"Invalid range format: '{range_str}'. Expected format: 'start-end' (e.g., '1-7')")


def read_grouping_file(grouping_file: Path) -> List[Tuple[int, int]]:
    """
    Read the grouping file and parse chapter ranges.

    Args:
        grouping_file: Path to the text file containing chapter ranges

    Returns:
        List of (start, end) tuples for each book
    """
    books = []
    with open(grouping_file, 'r') as f:
        for line_num, line in enumerate(f, 1):
            line = line.strip()
            if not line or line.startswith('#'):  # Skip empty lines and comments
                continue
            try:
                books.append(parse_range(line))
            except ValueError as e:
                print(f"Error on line {line_num}: {e}", file=sys.stderr)
                sys.exit(1)
    return books


def get_chapter_file(input_folder: Path, pattern: str, chapter_num: int) -> Path:
    """
    Get the CBZ file path for a specific chapter number.

    Args:
        input_folder: Folder containing CBZ files
        pattern: Filename pattern with {} placeholder (e.g., 'Chapter {}')
        chapter_num: Chapter number to find

    Returns:
        Path to the chapter CBZ file

    Raises:
        FileNotFoundError: If the chapter file doesn't exist
    """
    filename = pattern.replace('{}', str(chapter_num)) + '.cbz'
    file_path = input_folder / filename

    if not file_path.exists():
        raise FileNotFoundError(f"Chapter file not found: {file_path}")

    return file_path


def extract_images_from_cbz(cbz_path: Path) -> List[Tuple[str, bytes]]:
    """
    Extract all images from a CBZ file.

    Args:
        cbz_path: Path to the CBZ file

    Returns:
        List of (filename, image_data) tuples
    """
    images = []
    with zipfile.ZipFile(cbz_path, 'r') as zip_ref:
        for file_info in zip_ref.infolist():
            # Skip directories and hidden files
            if file_info.is_dir() or file_info.filename.startswith('.'):
                continue

            # Check if it's an image file
            ext = os.path.splitext(file_info.filename)[1].lower()
            if ext in ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.webp']:
                image_data = zip_ref.read(file_info.filename)
                images.append((file_info.filename, image_data))

    return images


def combine_chapters_to_book(
    input_folder: Path,
    pattern: str,
    start_chapter: int,
    end_chapter: int,
    output_path: Path
) -> None:
    """
    Combine multiple chapter CBZ files into a single book CBZ file.

    Args:
        input_folder: Folder containing chapter CBZ files
        pattern: Filename pattern for chapters
        start_chapter: First chapter number (inclusive)
        end_chapter: Last chapter number (inclusive)
        output_path: Path for the output book CBZ file
    """
    print(f"Creating {output_path.name} from chapters {start_chapter}-{end_chapter}...")

    all_images = []
    image_counter = 1

    # Process each chapter in order
    for chapter_num in range(start_chapter, end_chapter + 1):
        try:
            chapter_file = get_chapter_file(input_folder, pattern, chapter_num)
            print(f"  Processing {chapter_file.name}...")

            images = extract_images_from_cbz(chapter_file)

            # Rename images to maintain order across chapters
            for original_name, image_data in images:
                ext = os.path.splitext(original_name)[1]
                new_name = f"{image_counter:05d}{ext}"
                all_images.append((new_name, image_data))
                image_counter += 1

        except FileNotFoundError as e:
            print(f"  Warning: {e}", file=sys.stderr)
            continue

    if not all_images:
        print(f"  Error: No images found for book. Skipping.", file=sys.stderr)
        return

    # Create the combined CBZ file
    with zipfile.ZipFile(output_path, 'w', zipfile.ZIP_DEFLATED) as zip_ref:
        for filename, image_data in all_images:
            zip_ref.writestr(filename, image_data)

    print(f"  ✓ Created {output_path.name} with {len(all_images)} images")


def main():
    """Main entry point for the CBZ combiner."""
    parser = argparse.ArgumentParser(
        description='Combine multiple CBZ chapter files into book collections',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s -i ./manga -g books.txt -p "Chapter {}" -o ./output -n "MyManga"
  %(prog)s --input-folder ./comics --grouping-file chapters.txt --pattern "Ch{}" --output-folder ./books --prefix "Series1"

Grouping file format:
  Each line defines one book as a chapter range.
  Format: start-end
  Example:
    1-7
    8-15
    16-23
  This creates 3 books from chapters 1-7, 8-15, and 16-23.

  Lines starting with # are treated as comments.
  Empty lines are ignored.
        """
    )

    parser.add_argument(
        '-i', '--input-folder',
        type=Path,
        required=True,
        help='Folder containing the CBZ chapter files'
    )

    parser.add_argument(
        '-g', '--grouping-file',
        type=Path,
        required=True,
        help='Text file defining which chapters belong to which book (one range per line, e.g., "1-7")'
    )

    parser.add_argument(
        '-p', '--pattern',
        type=str,
        required=True,
        help='Filename pattern for chapters with {} as placeholder (e.g., "Chapter {}" for "Chapter 17.cbz")'
    )

    parser.add_argument(
        '-o', '--output-folder',
        type=Path,
        required=True,
        help='Folder where combined book CBZ files will be saved'
    )

    parser.add_argument(
        '-n', '--prefix',
        type=str,
        required=True,
        help='Prefix for output book filenames (e.g., "MyManga" creates "MyManga_book_1.cbz")'
    )

    args = parser.parse_args()

    # Validate input folder
    if not args.input_folder.exists():
        print(f"Error: Input folder does not exist: {args.input_folder}", file=sys.stderr)
        sys.exit(1)

    if not args.input_folder.is_dir():
        print(f"Error: Input path is not a folder: {args.input_folder}", file=sys.stderr)
        sys.exit(1)

    # Validate grouping file
    if not args.grouping_file.exists():
        print(f"Error: Grouping file does not exist: {args.grouping_file}", file=sys.stderr)
        sys.exit(1)

    # Validate pattern
    if '{}' not in args.pattern:
        print("Error: Pattern must contain {} placeholder for chapter number", file=sys.stderr)
        sys.exit(1)

    # Create output folder if it doesn't exist
    args.output_folder.mkdir(parents=True, exist_ok=True)

    # Read grouping file
    print(f"Reading grouping file: {args.grouping_file}")
    books = read_grouping_file(args.grouping_file)
    print(f"Found {len(books)} book(s) to create\n")

    # Process each book
    for book_num, (start_chapter, end_chapter) in enumerate(books, 1):
        output_filename = f"{args.prefix}_book_{book_num}.cbz"
        output_path = args.output_folder / output_filename

        combine_chapters_to_book(
            args.input_folder,
            args.pattern,
            start_chapter,
            end_chapter,
            output_path
        )
        print()

    print(f"✓ All done! Created {len(books)} book(s) in {args.output_folder}")


if __name__ == '__main__':
    main()
