# Contributing to Word to PDF Converter

Thank you for considering contributing to this project! This document provides guidelines and instructions for contributing.

## Table of Contents

1. [Code of Conduct](#code-of-conduct)
2. [How Can I Contribute?](#how-can-i-contribute)
3. [Development Setup](#development-setup)
4. [Coding Standards](#coding-standards)
5. [Commit Guidelines](#commit-guidelines)
6. [Pull Request Process](#pull-request-process)
7. [Testing](#testing)

## Code of Conduct

### Our Pledge

We are committed to providing a welcoming and inspiring community for all. Please be respectful and constructive in your interactions.

### Expected Behavior

- Use welcoming and inclusive language
- Be respectful of differing viewpoints
- Accept constructive criticism gracefully
- Focus on what is best for the community
- Show empathy towards other community members

## How Can I Contribute?

### Reporting Bugs

Before creating bug reports, please check existing issues to avoid duplicates.

**When reporting bugs, include:**
- Detailed description of the issue
- Steps to reproduce the problem
- Expected vs actual behavior
- Screenshots (if applicable)
- Environment details (OS, Python version, etc.)
- Sample DOCX file (if relevant and not sensitive)

**Bug Report Template:**

```markdown
**Description:**
Brief description of the bug

**Steps to Reproduce:**
1. Step one
2. Step two
3. ...

**Expected Behavior:**
What should happen

**Actual Behavior:**
What actually happens

**Environment:**
- OS: [e.g., Windows 10, macOS 12.0, Ubuntu 20.04]
- Python Version: [e.g., 3.9.5]
- Converter Version: [e.g., 1.0.0]

**Additional Context:**
Any other relevant information
```

### Suggesting Enhancements

Enhancement suggestions are tracked as GitHub issues.

**When suggesting enhancements, include:**
- Clear description of the enhancement
- Why this enhancement would be useful
- Possible implementation approach
- Examples of similar features (if applicable)

### Your First Code Contribution

Unsure where to start? Look for issues labeled:
- `good first issue` - Simple issues for beginners
- `help wanted` - Issues where we need community help
- `documentation` - Improvements to documentation

## Development Setup

### 1. Fork and Clone

```bash
# Fork the repository on GitHub, then:
git clone https://github.com/YOUR-USERNAME/docx-to-pdf-converter.git
cd docx-to-pdf-converter
```

### 2. Create a Virtual Environment

```bash
# Linux/macOS
python3 -m venv venv
source venv/bin/activate

# Windows
python -m venv venv
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
# Install main dependencies
pip install -r requirements.txt

# Install development dependencies (if you create a dev-requirements.txt)
pip install -r dev-requirements.txt
```

### 4. Create a Branch

```bash
# Create a branch for your changes
git checkout -b feature/your-feature-name
# or
git checkout -b fix/bug-description
```

## Coding Standards

### Python Style Guide

Follow [PEP 8](https://www.python.org/dev/peps/pep-0008/) style guide.

**Key Points:**
- Use 4 spaces for indentation
- Maximum line length: 100 characters
- Use descriptive variable names
- Add docstrings to functions and classes
- Use type hints where appropriate

**Example:**

```python
def convert_document(input_path: str, output_path: str) -> bool:
    """
    Convert a DOCX document to PDF.

    Args:
        input_path: Path to input DOCX file
        output_path: Path to output PDF file

    Returns:
        True if conversion successful, False otherwise
    """
    # Implementation
    pass
```

### Code Organization

- Keep functions focused and single-purpose
- Use meaningful names for variables and functions
- Add comments for complex logic
- Group related functionality together
- Avoid deep nesting (max 3-4 levels)

### Documentation

- Add docstrings to all public functions and classes
- Update README.md if adding new features
- Update USAGE.md with examples
- Comment complex algorithms

## Commit Guidelines

### Commit Message Format

```
<type>(<scope>): <subject>

<body>

<footer>
```

**Types:**
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation changes
- `style`: Code style changes (formatting, etc.)
- `refactor`: Code refactoring
- `test`: Adding or updating tests
- `chore`: Maintenance tasks

**Examples:**

```
feat(converter): add support for landscape orientation

- Detect page orientation in DOCX
- Set appropriate PDF page size
- Add tests for landscape documents

Closes #123
```

```
fix(gui): resolve drag-and-drop issue on Linux

The drag-and-drop functionality was not working on some Linux
distributions due to missing tkinterdnd2 configuration.

Fixes #456
```

### Commit Best Practices

- Write clear, concise commit messages
- Make atomic commits (one logical change per commit)
- Reference issues in commit messages
- Don't commit generated files or dependencies

## Pull Request Process

### Before Submitting

1. **Test your changes**
   - Test with various DOCX files
   - Verify GUI and CLI both work
   - Check for errors and edge cases

2. **Update documentation**
   - Update README.md if needed
   - Add examples to USAGE.md
   - Update code comments

3. **Code quality**
   - Follow coding standards
   - Remove debug code
   - Clean up commented code

### Submitting a Pull Request

1. **Push your branch**
   ```bash
   git push origin feature/your-feature-name
   ```

2. **Create Pull Request**
   - Go to GitHub and create a PR
   - Use a clear title and description
   - Reference related issues
   - Explain what changes were made and why

3. **PR Description Template**
   ```markdown
   ## Description
   Brief description of changes

   ## Type of Change
   - [ ] Bug fix
   - [ ] New feature
   - [ ] Documentation update
   - [ ] Code refactoring

   ## Changes Made
   - Change 1
   - Change 2
   - ...

   ## Testing
   - [ ] Tested with GUI
   - [ ] Tested with CLI
   - [ ] Tested with sample documents
   - [ ] No errors in console

   ## Related Issues
   Fixes #123
   Related to #456

   ## Screenshots (if applicable)
   ```

4. **Respond to feedback**
   - Address review comments
   - Make requested changes
   - Keep the conversation constructive

### PR Review Process

- Maintainers will review your PR
- May request changes or clarifications
- Once approved, PR will be merged
- Your contribution will be credited

## Testing

### Manual Testing

**For GUI Changes:**
1. Test drag-and-drop functionality
2. Test file browsing
3. Verify progress tracking
4. Check output naming options
5. Test batch conversion
6. Verify error handling

**For CLI Changes:**
1. Test single file conversion
2. Test batch mode
3. Verify all command-line options
4. Check error messages
5. Test with various file paths

**For Converter Changes:**
1. Test with various document types
2. Verify formatting preservation
3. Check image handling
4. Test table conversion
5. Verify with large documents

### Test Cases

Create test DOCX files with:
- Different formatting (bold, italic, colors)
- Images of various sizes
- Tables with different structures
- Multiple pages
- Different fonts
- Headers and footers

### Automated Testing (Future)

We plan to add automated tests. Check back for updates.

## Questions?

If you have questions about contributing:
- Open an issue with the `question` label
- Review existing documentation
- Check closed issues for similar questions

## Recognition

Contributors will be recognized in:
- GitHub contributors page
- Future CONTRIBUTORS.md file
- Release notes for significant contributions

---

Thank you for contributing to making document conversion more secure and accessible!
