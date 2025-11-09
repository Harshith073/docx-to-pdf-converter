# Examples Directory

This directory is for storing example DOCX files to test the converter.

## Usage

1. Place your test DOCX files in this directory
2. Use the converter to test with these files
3. Review the generated PDFs

## Creating Test Documents

### Basic Test Document

Create a simple Word document with:
- **Bold text**
- *Italic text*
- <u>Underlined text</u>
- Different font sizes
- Various colors

### Advanced Test Document

Create a complex Word document with:
- Multiple paragraphs with different alignments
- Tables with borders and shading
- Embedded images (PNG, JPG)
- Multiple pages
- Headers and footers
- Bulleted and numbered lists

## Testing

### Test with GUI

```bash
# From project root
python gui.py
# Then drag files from this directory into the GUI
```

### Test with CLI

```bash
# Convert single example file
python cli.py examples/test.docx

# Convert all examples
python cli.py "examples/*.docx" -b --output-dir examples/output
```

## Sample Files

You can create your own test files or download sample DOCX files from:
- Microsoft Office templates
- LibreOffice templates
- Online document repositories (ensure they're freely licensed)

## Notes

- PDF outputs are automatically ignored by .gitignore
- Don't commit sensitive or copyrighted documents
- Keep test files small (< 5 MB) for quick testing
- Include a variety of formatting for comprehensive tests

## Recommended Test Cases

1. **simple.docx** - Basic text formatting
2. **images.docx** - Document with embedded images
3. **tables.docx** - Complex tables and styling
4. **multipage.docx** - Long document with multiple pages
5. **mixed.docx** - Combination of all features

---

Add your test files here and they will be ignored by git (except .docx files under 1MB if you choose to commit them for testing purposes).
