# 📖 Detailed Usage Guide

This guide provides comprehensive instructions for using the Word to PDF Converter.

## Table of Contents

1. [Quick Start](#quick-start)
2. [GUI Application](#gui-application)
3. [Command-Line Interface](#command-line-interface)
4. [Python API](#python-api)
5. [Tips & Best Practices](#tips--best-practices)
6. [Troubleshooting](#troubleshooting)

## Quick Start

### First Time Setup

```bash
# 1. Navigate to project directory
cd docx-to-pdf-converter

# 2. Create virtual environment
python -m venv venv

# 3. Activate virtual environment
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# 4. Install dependencies
pip install -r requirements.txt

# 5. Run the GUI application
python gui.py
```

## GUI Application

### Starting the GUI

```bash
python gui.py
```

### Step-by-Step Guide

#### Step 1: Add Files

**Method 1: Drag and Drop**
1. Open File Explorer (Windows) or Finder (macOS)
2. Select one or more .docx files
3. Drag them into the "Drag & Drop" area
4. Files appear in the "Selected Files" list

**Method 2: Browse**
1. Click "Browse Files" button
2. Navigate to your documents
3. Select one or multiple .docx files
4. Click "Open"

**Managing Files**
- View all added files in the list
- Remove individual files: Select and click "Remove Selected"
- Clear all files: Click "Clear All"

#### Step 2: Configure Output Settings

**Output Directory**
- Default: Same folder as source file
- Custom: Click "Browse" to select a different folder
- Tip: Create a dedicated "PDFs" folder for organized output

**File Naming Options**

**Same as Source**
- Input: `report.docx`
- Output: `report.pdf`

**Add Prefix**
- Prefix: `final_`
- Input: `report.docx`
- Output: `final_report.pdf`

**Add Suffix**
- Suffix: `_converted`
- Input: `report.docx`
- Output: `report_converted.pdf`

#### Step 3: Convert

1. Review your file list and settings
2. Click "Start Conversion"
3. Watch the progress bar
4. Wait for completion message
5. Find your PDFs in the output directory

### Advanced GUI Features

**Batch Processing**
- Add up to hundreds of files
- All files convert sequentially
- Individual progress tracking
- Automatic error handling

**Progress Tracking**
- Real-time progress bar
- Status messages for each step
- Completion statistics
- Error reporting

## Command-Line Interface

### Basic Commands

#### Single File Conversion

```bash
# Convert with default settings
python cli.py document.docx

# Output: document.pdf (in same directory)
```

#### Specify Output File

```bash
# Custom output path
python cli.py input.docx -o /path/to/output.pdf

# Custom name in same directory
python cli.py input.docx -o renamed.pdf
```

#### Batch Conversion

```bash
# Convert all DOCX files in current directory
python cli.py "*.docx" -b

# Convert all DOCX files in subdirectories
python cli.py "**/*.docx" -b

# Convert files in specific directory
python cli.py "documents/*.docx" -b
```

### Advanced CLI Options

#### Custom Output Directory

```bash
# Create 'pdfs' folder and convert all files there
python cli.py "*.docx" -b --output-dir ./pdfs

# Full path example
python cli.py "*.docx" -b --output-dir /Users/name/Documents/PDFs
```

#### File Naming

```bash
# Add prefix
python cli.py "*.docx" -b --prefix "converted_"
# Output: converted_document.pdf

# Add suffix
python cli.py "*.docx" -b --suffix "_backup"
# Output: document_backup.pdf

# Combine prefix and suffix
python cli.py "*.docx" -b --prefix "final_" --suffix "_v1"
# Output: final_document_v1.pdf
```

#### Complex Examples

```bash
# Convert legal documents with organization
python cli.py "legal/*.docx" -b \
  --output-dir ./legal-pdfs \
  --prefix "legal_" \
  --suffix "_final"

# Process reports with version control
python cli.py "reports/*.docx" -b \
  --output-dir ./reports-pdf \
  --suffix "_$(date +%Y%m%d)"

# Convert with progress to specific location
python cli.py "contracts/*.docx" -b \
  --output-dir /secure/storage/pdfs \
  --prefix "contract_"
```

### CLI Options Reference

```
usage: cli.py [-h] [-o OUTPUT] [-b] [--output-dir OUTPUT_DIR]
              [--prefix PREFIX] [--suffix SUFFIX] [--version]
              input

positional arguments:
  input                 Input DOCX file or pattern

optional arguments:
  -h, --help            Show help message
  -o OUTPUT             Output PDF file path
  -b, --batch           Batch mode for multiple files
  --output-dir DIR      Output directory for batch mode
  --prefix PREFIX       Add prefix to output filename
  --suffix SUFFIX       Add suffix to output filename
  --version             Show version information
```

## Python API

### Basic Usage

```python
from converter import DocxToPdfConverter

# Create converter instance
converter = DocxToPdfConverter()

# Convert single file
success = converter.convert('input.docx', 'output.pdf')

if success:
    print("Conversion successful!")
else:
    print("Conversion failed!")
```

### With Progress Callback

```python
from converter import DocxToPdfConverter

def progress_handler(progress, message):
    print(f"Progress: {progress}% - {message}")

converter = DocxToPdfConverter()
converter.convert(
    'input.docx',
    'output.pdf',
    progress_callback=progress_handler
)
```

### Batch Conversion

```python
from converter import DocxToPdfConverter

# Prepare file pairs
files = [
    ('doc1.docx', 'doc1.pdf'),
    ('doc2.docx', 'doc2.pdf'),
    ('doc3.docx', 'doc3.pdf'),
]

converter = DocxToPdfConverter()
results = converter.batch_convert(files)

print(f"Successful: {results['successful']}")
print(f"Failed: {results['failed']}")

# Show errors
for file, error in results['errors']:
    print(f"Error in {file}: {error}")
```

### Integration Example

```python
import os
from pathlib import Path
from converter import DocxToPdfConverter

def convert_directory(input_dir, output_dir):
    """Convert all DOCX files in a directory"""

    # Create output directory
    os.makedirs(output_dir, exist_ok=True)

    # Find all DOCX files
    docx_files = Path(input_dir).glob('**/*.docx')

    # Prepare file pairs
    file_pairs = []
    for docx_file in docx_files:
        pdf_name = docx_file.stem + '.pdf'
        pdf_path = Path(output_dir) / pdf_name
        file_pairs.append((str(docx_file), str(pdf_path)))

    # Convert
    converter = DocxToPdfConverter()
    results = converter.batch_convert(file_pairs)

    return results

# Usage
results = convert_directory('./documents', './pdfs')
print(f"Converted {results['successful']} files")
```

## Tips & Best Practices

### For Best Results

1. **Document Preparation**
   - Use standard fonts (Arial, Times New Roman, Calibri)
   - Avoid complex formatting when possible
   - Embed all images in the DOCX file
   - Test with a sample document first

2. **Batch Processing**
   - Process similar documents together
   - Use consistent naming conventions
   - Keep backup of original files
   - Review first PDF before batch converting

3. **Organization**
   - Create separate folders for PDFs
   - Use meaningful prefixes/suffixes
   - Include dates in filenames for versions
   - Maintain a log of conversions

4. **Performance**
   - Close other applications for large batches
   - Process very large files individually
   - Monitor disk space for large batches
   - Use SSD for faster processing

### Security Best Practices

1. **Sensitive Documents**
   - Verify offline mode (disconnect internet)
   - Use encrypted storage for outputs
   - Securely delete originals if needed
   - Don't share PDFs without review

2. **File Management**
   - Regular backups of important documents
   - Use version control for critical files
   - Implement access controls
   - Audit trail for conversions

## Troubleshooting

### GUI Issues

**Problem**: GUI won't start
```bash
# Solution: Check tkinter installation
python -c "import tkinter"

# If error, install tkinter:
# Ubuntu/Debian:
sudo apt-get install python3-tk

# macOS (usually pre-installed)
# Windows (included with Python)
```

**Problem**: Drag and drop not working
```bash
# Solution: Reinstall tkinterdnd2
pip uninstall tkinterdnd2
pip install tkinterdnd2
```

### Conversion Issues

**Problem**: Images missing in PDF
- **Cause**: Images not embedded in DOCX
- **Solution**: In Word, use "Insert > Pictures > This Device"

**Problem**: Formatting looks different
- **Cause**: Complex formatting not fully supported
- **Solution**: Simplify formatting or manually adjust PDF

**Problem**: Conversion fails
- **Check**: File is valid DOCX (not DOC)
- **Check**: File is not password protected
- **Check**: Sufficient disk space
- **Check**: File not corrupted

### Performance Issues

**Problem**: Slow conversion
- Large files take longer (expected)
- Close other applications
- Use SSD if available
- Process smaller batches

**Problem**: High memory usage
- Expected for large documents with images
- Close other applications
- Process files individually
- Restart application between large batches

### Error Messages

**"File not found"**
- Check file path is correct
- Use absolute paths
- Verify file exists

**"Permission denied"**
- Check file is not open in another program
- Verify write permissions for output directory
- Run as administrator (Windows) if needed

**"Invalid DOCX file"**
- File may be corrupted
- Try opening in Word first
- Save as new DOCX file
- Check file extension is .docx not .doc

## Getting Help

1. **Check Documentation**
   - README.md for overview
   - This file (USAGE.md) for details
   - Code comments for technical details

2. **Common Issues**
   - Review Troubleshooting section
   - Check GitHub Issues for similar problems

3. **Report Bugs**
   - Open issue on GitHub
   - Include error messages
   - Provide sample file (if possible)
   - Describe steps to reproduce

4. **Feature Requests**
   - Check roadmap in README
   - Open issue with detailed description
   - Explain use case

---

**Happy Converting! 📄➡️📕**
