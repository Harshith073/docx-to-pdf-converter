# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2024-11-09

### Added
- Initial release of Word to PDF Converter
- Core conversion engine using python-docx and ReportLab
- Graphical User Interface (GUI) with tkinter
  - Drag-and-drop file support
  - Batch conversion capability
  - Real-time progress tracking
  - File naming options (prefix/suffix)
  - Custom output directory selection
- Command-Line Interface (CLI)
  - Single file conversion
  - Batch mode with glob patterns
  - Flexible file naming options
  - Progress visualization
- Format preservation features
  - Text formatting (bold, italic, underline)
  - Font sizes and colors
  - Paragraph alignment
  - Tables with styling
  - Embedded images
- Complete documentation
  - README.md with quick start guide
  - USAGE.md with detailed instructions
  - CONTRIBUTING.md for contributors
  - Code documentation and comments
- Installation automation
  - setup.sh for Linux/macOS
  - setup.bat for Windows
- Security and privacy focus
  - 100% offline operation
  - No external API dependencies
  - No cloud services required
  - Local-only processing

### Features
- **Offline Processing**: All conversions happen locally without internet
- **Batch Support**: Convert multiple files in one operation
- **Progress Tracking**: Visual feedback during conversion
- **Format Retention**: Preserves text formatting, images, and tables
- **Flexible Naming**: Custom prefixes, suffixes, and output directories
- **Cross-Platform**: Works on Windows, macOS, and Linux
- **User-Friendly**: Both GUI and CLI interfaces available
- **Secure**: No data leaves your computer

### Technical Details
- Python 3.7+ support
- Dependencies: python-docx, reportlab, tkinterdnd2, Pillow
- MIT License
- Modular architecture for easy maintenance
- Comprehensive error handling
- Logging support for debugging

## [Unreleased]

### Planned Features
- PDF/A format support for archival
- Watermark support
- Header/footer preservation
- Page number handling
- Advanced table formatting improvements
- Hyperlink preservation
- Custom page sizes
- Output PDF encryption options
- Configuration file support
- Automated testing suite
- Performance optimizations for large files
- Multi-language support
- Dark mode for GUI
- Undo/redo functionality
- Conversion history
- Template support

### Under Consideration
- Support for older .doc format
- Cloud sync integration (optional)
- Scheduled/watched folder conversion
- Email integration
- Web interface
- REST API
- Docker container
- Plugin system

---

## Version History

### Version Numbering

We use [Semantic Versioning](https://semver.org/):
- **MAJOR** version for incompatible API changes
- **MINOR** version for new functionality (backwards compatible)
- **PATCH** version for backwards compatible bug fixes

### Release Notes

For detailed information about each release, see the [Releases](https://github.com/Harshith073/docx-to-pdf-converter/releases) page.

### Upgrade Guide

When upgrading between versions:
1. Check this CHANGELOG for breaking changes
2. Update dependencies: `pip install -r requirements.txt --upgrade`
3. Review new features in documentation
4. Test with sample documents before production use

---

**Legend:**
- `Added` for new features
- `Changed` for changes in existing functionality
- `Deprecated` for soon-to-be removed features
- `Removed` for now removed features
- `Fixed` for any bug fixes
- `Security` for vulnerability fixes
