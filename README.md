# CBZ Combiner

A Python tool to combine multiple CBZ (Comic Book Archive) chapter files into larger book collections.

## Overview

CBZ files are compressed archives (essentially ZIP files) containing images that represent comic book pages. This tool allows you to:
- Combine multiple chapter CBZ files into single book CBZ files
- Define custom groupings of chapters into books
- Maintain proper image order across combined chapters
- Handle flexible chapter naming patterns

## Features

- ✅ Combine multiple CBZ chapters into book collections
- ✅ Flexible chapter naming patterns (e.g., "Chapter {}", "Ch{}", etc.)
- ✅ Range-based chapter grouping via text file
- ✅ Automatic image ordering and renaming
- ✅ Support for multiple image formats (JPG, PNG, GIF, BMP, WEBP)
- ✅ Comment support in grouping files
- ✅ Detailed progress output

## Requirements

- Python 3.7 or higher
- No external dependencies (uses only Python standard library)

## Installation

1. Clone this repository:
```bash
git clone https://github.com/yourusername/cbz-combiner.git
cd cbz-combiner
```

2. Make the script executable (optional, Unix/Linux/Mac):
```bash
chmod +x cbz_combiner.py
```

## Usage

### Basic Command

```bash
python cbz_combiner.py -i INPUT_FOLDER -g GROUPING_FILE -p PATTERN -o OUTPUT_FOLDER -n PREFIX
```

### Arguments

| Argument | Short | Required | Description |
|----------|-------|----------|-------------|
| `--input-folder` | `-i` | Yes | Folder containing the CBZ chapter files |
| `--grouping-file` | `-g` | Yes | Text file defining chapter-to-book groupings |
| `--pattern` | `-p` | Yes | Filename pattern with `{}` placeholder (e.g., `"Chapter {}"`) |
| `--output-folder` | `-o` | Yes | Folder where combined book CBZ files will be saved |
| `--prefix` | `-n` | Yes | Prefix for output book filenames |

### Grouping File Format

Create a text file where each line represents one book and contains a chapter range:

```
1-7
8-15
16-23
```

This example creates:
- Book 1: Chapters 1-7
- Book 2: Chapters 8-15
- Book 3: Chapters 16-23

**Features:**
- One range per line in format `start-end`
- Empty lines are ignored
- Lines starting with `#` are treated as comments
- Ranges are inclusive (1-7 includes both chapter 1 and 7)

### Example Grouping File

```
# Death Note - Volume grouping
# First arc
1-7

# Second arc
8-15

# Final arc
16-23
```

## Examples

### Example 1: Combine Death Note chapters

If you have chapters named `Chapter 1.cbz`, `Chapter 2.cbz`, etc.:

```bash
python cbz_combiner.py \
  -i "Death Note" \
  -g books.txt \
  -p "Chapter {}" \
  -o "output" \
  -n "DeathNote"
```

This creates:
- `DeathNote_book_1.cbz`
- `DeathNote_book_2.cbz`
- `DeathNote_book_3.cbz`

### Example 2: Different chapter naming

If your chapters are named `Ch001.cbz`, `Ch002.cbz`, etc.:

```bash
python cbz_combiner.py \
  -i "manga" \
  -g grouping.txt \
  -p "Ch{:03d}" \
  -o "books" \
  -n "MyManga"
```

Note: For padded numbers, you need to use Python string formatting in the pattern.

### Example 3: Simple numeric naming

If your chapters are just `1.cbz`, `2.cbz`, etc.:

```bash
python cbz_combiner.py \
  -i "chapters" \
  -g books.txt \
  -p "{}" \
  -o "combined" \
  -n "Series"
```

## How It Works

1. **Read Grouping File**: Parses the text file to determine which chapters belong to which book
2. **Find Chapter Files**: Locates CBZ files matching the specified pattern
3. **Extract Images**: Opens each chapter CBZ file and extracts all images
4. **Combine & Reorder**: Merges images from all chapters, renaming them sequentially (00001.jpg, 00002.jpg, etc.)
5. **Create Book CBZ**: Packages all images into a new CBZ file for each book

## Output

The script provides detailed progress information:

```
Reading grouping file: books.txt
Found 3 book(s) to create

Creating DeathNote_book_1.cbz from chapters 1-7...
  Processing Chapter 1.cbz...
  Processing Chapter 2.cbz...
  ...
  ✓ Created DeathNote_book_1.cbz with 245 images

Creating DeathNote_book_2.cbz from chapters 8-15...
  ...

✓ All done! Created 3 book(s) in ./output
```

## Supported Image Formats

The following image formats are recognized and included:
- JPEG (`.jpg`, `.jpeg`)
- PNG (`.png`)
- GIF (`.gif`)
- BMP (`.bmp`)
- WebP (`.webp`)

## Error Handling

- **Missing Chapter**: If a chapter file is missing, a warning is printed and the script continues with available chapters
- **Invalid Range**: If the grouping file contains invalid range syntax, the script exits with an error message
- **No Images Found**: If no images are found for a book, the book is skipped with a warning

## Tips

1. **Test First**: Try with a small grouping file (1-2 books) to verify everything works as expected
2. **Backup Originals**: Keep your original chapter files safe - this tool creates new files and doesn't modify originals
3. **Check File Sizes**: Combined book files will be large - ensure you have sufficient disk space
4. **Pattern Matching**: The pattern must match exactly - "Chapter {}" will match "Chapter 17.cbz" but not "chapter 17.cbz" (note the lowercase)

## Troubleshooting

### "Chapter file not found" error
- Verify your pattern matches your actual filenames exactly
- Check that the chapter numbers in your grouping file match existing files
- Ensure you're using the correct input folder path

### "Invalid range format" error
- Verify each line in your grouping file is in format `start-end` (e.g., `1-7`)
- Check for extra spaces or invalid characters
- Ensure both start and end are integers

### Output files are very large
- This is normal - combined books contain all images from multiple chapters
- CBZ files use ZIP compression, so they're already compressed
- Consider splitting into smaller books if file size is a concern

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Author

Created as a tool for managing comic book chapter collections.

## Acknowledgments

- CBZ format is based on the ZIP compression standard
- Thanks to the comic book reader community for maintaining the CBZ format
