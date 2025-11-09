#!/usr/bin/env python3
"""
Command-line interface for DOCX to PDF Converter
For users who prefer terminal-based workflows
"""

import argparse
import os
import sys
from pathlib import Path
from converter import DocxToPdfConverter
import glob


def progress_callback(progress, message):
    """Simple progress callback for CLI"""
    bar_length = 40
    filled = int(bar_length * progress / 100)
    bar = '█' * filled + '░' * (bar_length - filled)
    print(f'\r[{bar}] {progress}% - {message}', end='', flush=True)
    if progress >= 100 or progress < 0:
        print()  # New line when complete


def convert_single(input_file, output_file=None, prefix="", suffix=""):
    """Convert a single DOCX file to PDF"""
    if not os.path.exists(input_file):
        print(f"Error: Input file not found: {input_file}")
        return False

    if not input_file.lower().endswith('.docx'):
        print(f"Error: Input file must be a .docx file: {input_file}")
        return False

    # Generate output filename if not provided
    if not output_file:
        input_path = Path(input_file)
        base_name = input_path.stem
        output_name = f"{prefix}{base_name}{suffix}.pdf"
        output_file = str(input_path.parent / output_name)

    print(f"Converting: {input_file}")
    print(f"Output: {output_file}")
    print()

    converter = DocxToPdfConverter()
    success = converter.convert(input_file, output_file, progress_callback)

    if success:
        print(f"✓ Conversion successful!")
        print(f"  Output saved to: {output_file}")
        return True
    else:
        print(f"✗ Conversion failed!")
        return False


def convert_batch(input_pattern, output_dir=None, prefix="", suffix=""):
    """Convert multiple DOCX files matching a pattern"""
    # Find all matching files
    files = glob.glob(input_pattern, recursive=True)
    docx_files = [f for f in files if f.lower().endswith('.docx')]

    if not docx_files:
        print(f"Error: No DOCX files found matching pattern: {input_pattern}")
        return False

    print(f"Found {len(docx_files)} DOCX file(s)")
    print()

    # Prepare file pairs
    file_pairs = []
    for docx_file in docx_files:
        input_path = Path(docx_file)
        base_name = input_path.stem
        output_name = f"{prefix}{base_name}{suffix}.pdf"

        if output_dir:
            output_path = Path(output_dir) / output_name
        else:
            output_path = input_path.parent / output_name

        file_pairs.append((str(input_path), str(output_path)))

    # Convert files
    converter = DocxToPdfConverter()

    print("Starting batch conversion...")
    print()

    successful = 0
    failed = 0

    for idx, (docx_path, pdf_path) in enumerate(file_pairs, 1):
        print(f"[{idx}/{len(file_pairs)}] {os.path.basename(docx_path)}")

        def batch_progress(progress, message):
            bar_length = 30
            filled = int(bar_length * progress / 100)
            bar = '█' * filled + '░' * (bar_length - filled)
            print(f'  [{bar}] {progress}%', end='\r', flush=True)
            if progress >= 100 or progress < 0:
                print()

        success = converter.convert(docx_path, pdf_path, batch_progress)

        if success:
            print(f"  ✓ Success: {os.path.basename(pdf_path)}")
            successful += 1
        else:
            print(f"  ✗ Failed")
            failed += 1

        print()

    # Summary
    print("=" * 60)
    print(f"Batch conversion complete!")
    print(f"  Total: {len(file_pairs)}")
    print(f"  Successful: {successful}")
    print(f"  Failed: {failed}")
    print("=" * 60)

    return successful > 0


def main():
    parser = argparse.ArgumentParser(
        description="Convert Word documents (.docx) to PDF - Offline & Secure",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Convert single file
  python cli.py document.docx

  # Convert with custom output name
  python cli.py document.docx -o output.pdf

  # Convert all DOCX files in a directory
  python cli.py "documents/*.docx" -b

  # Convert with prefix
  python cli.py "*.docx" -b --prefix "converted_"

  # Convert with suffix
  python cli.py "*.docx" -b --suffix "_backup"

  # Convert to specific output directory
  python cli.py "*.docx" -b --output-dir ./pdf_files
        """
    )

    parser.add_argument(
        'input',
        help='Input DOCX file or pattern (use quotes for patterns like "*.docx")'
    )

    parser.add_argument(
        '-o', '--output',
        help='Output PDF file path (single file mode only)',
        default=None
    )

    parser.add_argument(
        '-b', '--batch',
        action='store_true',
        help='Batch mode: process multiple files matching input pattern'
    )

    parser.add_argument(
        '--output-dir',
        help='Output directory for batch mode (default: same as source)',
        default=None
    )

    parser.add_argument(
        '--prefix',
        help='Add prefix to output filename (e.g., "converted_")',
        default=""
    )

    parser.add_argument(
        '--suffix',
        help='Add suffix to output filename (e.g., "_backup")',
        default=""
    )

    parser.add_argument(
        '--version',
        action='version',
        version='DOCX to PDF Converter v1.0.0'
    )

    args = parser.parse_args()

    # Validate output directory if specified
    if args.output_dir and not os.path.exists(args.output_dir):
        print(f"Creating output directory: {args.output_dir}")
        os.makedirs(args.output_dir, exist_ok=True)

    # Execute conversion
    try:
        if args.batch:
            success = convert_batch(
                args.input,
                args.output_dir,
                args.prefix,
                args.suffix
            )
        else:
            success = convert_single(
                args.input,
                args.output,
                args.prefix,
                args.suffix
            )

        sys.exit(0 if success else 1)

    except KeyboardInterrupt:
        print("\n\nConversion cancelled by user.")
        sys.exit(1)
    except Exception as e:
        print(f"\nError: {str(e)}")
        sys.exit(1)


if __name__ == "__main__":
    main()
