# Quick Start Guide

Get started with CBZ Combiner in 3 simple steps!

## Step 1: Prepare Your Grouping File

Create a text file (e.g., `my_books.txt`) that defines which chapters belong to each book:

```
1-12
13-24
25-36
```

Each line represents one book. The example above creates:
- Book 1 from chapters 1-12
- Book 2 from chapters 13-24
- Book 3 from chapters 25-36

**Tips:**
- You can copy `books.txt.example` as a starting point
- Add comments with `#` to organize your grouping file
- Leave empty lines for readability

## Step 2: Run the Script

```bash
python cbz_combiner.py \
  -i "/path/to/your/chapters" \
  -g my_books.txt \
  -p "Chapter {}" \
  -o "/path/to/output" \
  -n "MyMangaName"
```

**Replace:**
- `/path/to/your/chapters` - folder containing your CBZ chapter files
- `my_books.txt` - your grouping file from Step 1
- `"Chapter {}"` - pattern matching your chapter filenames (the `{}` is replaced with chapter number)
- `/path/to/output` - where you want the combined books saved
- `"MyMangaName"` - prefix for output files (creates `MyMangaName_book_1.cbz`, etc.)

## Step 3: Enjoy Your Combined Books!

The script will create combined CBZ files:
```
MyMangaName_book_1.cbz
MyMangaName_book_2.cbz
MyMangaName_book_3.cbz
```

Open them with any CBZ/comic book reader!

---

## Common Patterns

### Pattern Examples

Your chapter files are named... | Use this pattern
--- | ---
`Chapter 1.cbz`, `Chapter 2.cbz` | `"Chapter {}"`
`Ch 1.cbz`, `Ch 2.cbz` | `"Ch {}"`
`1.cbz`, `2.cbz` | `"{}"`
`chapter_1.cbz`, `chapter_2.cbz` | `"chapter_{}"`

**Important:** The pattern is case-sensitive and must match exactly!

### Example Workflows

#### Combining a complete manga series
```bash
# Create grouping file with all volumes
echo "1-10" > volumes.txt
echo "11-20" >> volumes.txt
echo "21-30" >> volumes.txt

# Run combiner
python cbz_combiner.py -i ./manga -g volumes.txt -p "Chapter {}" -o ./output -n "SeriesName"
```

#### Testing before full run
```bash
# Test with just the first book
echo "1-5" > test.txt
python cbz_combiner.py -i ./chapters -g test.txt -p "Chapter {}" -o ./test_output -n "Test"

# Verify output, then create full grouping file
```

---

## Troubleshooting

### Problem: "Chapter file not found"
**Solution:** Check that:
1. Your pattern matches your actual filenames exactly
2. The chapter numbers in your grouping file exist as files
3. Your input folder path is correct

Example: If your files are named `Chapter 1.cbz` but you use pattern `"chapter {}"` (lowercase), it won't match!

### Problem: "Invalid range format"
**Solution:** Ensure each line is in format `start-end`:
- ✅ Correct: `1-7`
- ❌ Wrong: `1 - 7` (spaces)
- ❌ Wrong: `1,7` (comma)
- ❌ Wrong: `1-7-12` (multiple ranges - put each on separate line)

### Problem: Output files are huge
**Solution:** This is normal! A combined book contains all images from multiple chapters. CBZ files are already compressed, so they can't be made much smaller without reducing image quality.

---

## Need More Help?

- See [README.md](README.md) for full documentation
- Check [CONTRIBUTING.md](CONTRIBUTING.md) to report issues
- Run `python cbz_combiner.py --help` for all options
