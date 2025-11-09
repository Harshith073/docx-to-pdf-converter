# 📄 Word to PDF Converter

A secure, offline document conversion tool that transforms Word files (.docx) into PDFs without using any external APIs or cloud services. Perfect for professionals managing sensitive documents who need privacy and reliability.

## 🌟 Features

- **🔒 100% Offline** - No internet required, no data leaves your computer
- **🎯 Drag & Drop GUI** - Intuitive interface for easy file management
- **📦 Batch Conversion** - Convert multiple files at once
- **📊 Progress Tracking** - Real-time conversion progress with visual feedback
- **🎨 Formatting Preservation** - Retains text formatting, images, tables, and layout
- **📝 Flexible File Naming** - Add prefixes/suffixes or keep original names
- **💻 CLI Support** - Command-line interface for automation and scripting
- **🚫 No Cloud Dependencies** - Works completely offline for maximum security

## 🔧 Technology Stack

- **python-docx** - Word document parsing
- **ReportLab** - PDF generation
- **tkinterdnd2** - Drag-and-drop GUI support
- **Pillow** - Image processing

## 📋 Requirements

- Python 3.7 or higher
- Operating System: Windows, macOS, or Linux

## 🚀 Installation

### 1. Clone the repository

```bash
git clone https://github.com/Harshith073/docx-to-pdf-converter.git
cd docx-to-pdf-converter
```

### 2. Create a virtual environment (recommended)

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

## 💡 Usage

### GUI Application (Recommended)

Launch the graphical user interface:

```bash
python gui.py
```

#### GUI Features:

1. **Add Files**
   - Drag and drop .docx files into the drop area
   - Or click "Browse Files" to select files manually
   - Files are displayed in the list with their output names

2. **Output Settings**
   - Choose output directory (default: same as source)
   - Select file naming option:
     - Same as source
     - Add prefix (e.g., "converted_")
     - Add suffix (e.g., "_backup")

3. **Convert**
   - Click "Start Conversion" to begin
   - Monitor progress with the progress bar
   - View real-time status updates

4. **Batch Operations**
   - Add multiple files for batch conversion
   - All files are processed sequentially
   - Progress tracked for each file

### Command-Line Interface

For automation and scripting:

#### Convert a single file:

```bash
python cli.py document.docx
```

#### Convert with custom output name:

```bash
python cli.py document.docx -o output.pdf
```

#### Batch convert all DOCX files in a directory:

```bash
python cli.py "documents/*.docx" -b
```

#### Add prefix to output files:

```bash
python cli.py "*.docx" -b --prefix "converted_"
```

#### Add suffix to output files:

```bash
python cli.py "*.docx" -b --suffix "_backup"
```

#### Convert to specific output directory:

```bash
python cli.py "*.docx" -b --output-dir ./pdf_files
```

#### Combine options:

```bash
python cli.py "reports/*.docx" -b --output-dir ./pdfs --prefix "final_"
```

### CLI Help

View all available options:

```bash
python cli.py --help
```

## 📂 Project Structure

```
docx-to-pdf-converter/
├── converter.py       # Core conversion logic
├── gui.py            # Graphical user interface
├── cli.py            # Command-line interface
├── requirements.txt  # Python dependencies
├── README.md         # This file
├── LICENSE           # License information
└── examples/         # Example documents (optional)
```

## 🎯 Use Cases

- **Legal Professionals** - Convert contracts and legal documents securely
- **Healthcare** - Handle patient documents with HIPAA compliance
- **Financial Services** - Process sensitive financial reports offline
- **Government** - Manage classified or sensitive documents
- **Education** - Convert academic papers and assignments
- **General Business** - Any scenario requiring document privacy

## 🔐 Security & Privacy

- **No Internet Connection Required** - All processing happens locally
- **No External APIs** - No data sent to third-party services
- **No Cloud Storage** - Files never leave your computer
- **Open Source** - Code is transparent and auditable
- **Offline Operation** - Can be used on air-gapped systems

## ⚙️ Advanced Features

### Format Preservation

The converter attempts to preserve:
- ✅ Text formatting (bold, italic, underline)
- ✅ Font sizes and colors
- ✅ Paragraph alignment
- ✅ Tables and borders
- ✅ Embedded images
- ✅ Basic page layout

### Batch Processing

- Process hundreds of files in one operation
- Automatic error handling and recovery
- Detailed conversion statistics
- Individual file progress tracking

### Custom Naming

- Keep original filenames
- Add descriptive prefixes (e.g., "legal_", "final_")
- Add version suffixes (e.g., "_v1", "_backup")
- Organize output with custom directories

## 🐛 Troubleshooting

### Common Issues

**Issue: "ModuleNotFoundError: No module named 'tkinterdnd2'"**
```bash
pip install tkinterdnd2
```

**Issue: GUI doesn't start on Linux**
```bash
# Install tkinter for your distribution
# Ubuntu/Debian:
sudo apt-get install python3-tk

# Fedora:
sudo dnf install python3-tkinter
```

**Issue: Conversion fails for complex documents**
- Some advanced Word features may not be fully supported
- Try simplifying the document format
- Check the console/log for specific error messages

**Issue: Images not appearing in PDF**
- Ensure images are embedded in the DOCX file
- Check image format compatibility
- Large images may be resized to fit the page

## 🤝 Contributing

Contributions are welcome! Please feel free to submit pull requests or open issues for bugs and feature requests.

### Development Setup

```bash
# Clone and setup
git clone https://github.com/Harshith073/docx-to-pdf-converter.git
cd docx-to-pdf-converter
python -m venv venv
source venv/bin/activate  # or venv\Scripts\activate on Windows
pip install -r requirements.txt

# Run tests (if available)
python -m pytest

# Run the application
python gui.py
```

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- **python-docx** - Microsoft Word document processing
- **ReportLab** - PDF generation toolkit
- **tkinterdnd2** - Drag-and-drop functionality

## 📞 Support

- **Issues**: [GitHub Issues](https://github.com/Harshith073/docx-to-pdf-converter/issues)
- **Documentation**: This README
- **Updates**: Check the repository for the latest version

## 🗺️ Roadmap

Future enhancements planned:
- [ ] PDF/A format support for archival
- [ ] Watermark support
- [ ] Header/footer preservation
- [ ] Page number handling
- [ ] Advanced table formatting
- [ ] Hyperlink preservation
- [ ] Custom page sizes
- [ ] Encryption options for output PDFs

## ⭐ Star History

If you find this tool useful, please consider giving it a star on GitHub!

---

**Built with ❤️ for privacy-conscious professionals**

**Version**: 1.0.0
**Last Updated**: November 2024
