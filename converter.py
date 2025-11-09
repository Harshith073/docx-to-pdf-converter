"""
Core DOCX to PDF conversion module
Handles the conversion logic using python-docx and ReportLab
"""

import os
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from reportlab.lib.pagesizes import letter, A4
from reportlab.lib.units import inch
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_RIGHT, TA_JUSTIFY
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image, PageBreak, Table, TableStyle
from reportlab.lib import colors
from io import BytesIO
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class DocxToPdfConverter:
    """Convert DOCX files to PDF while preserving formatting and images"""

    def __init__(self):
        self.styles = getSampleStyleSheet()
        self._setup_custom_styles()

    def _setup_custom_styles(self):
        """Setup custom paragraph styles"""
        # Add custom styles for different formatting
        custom_style = ParagraphStyle(
            'CustomStyle',
            parent=self.styles['Normal'],
            fontSize=12,
            leading=14,
            spaceAfter=6,
        )
        self.styles.add(custom_style)

    def _get_alignment(self, paragraph):
        """Convert DOCX alignment to ReportLab alignment"""
        alignment_map = {
            WD_ALIGN_PARAGRAPH.LEFT: TA_LEFT,
            WD_ALIGN_PARAGRAPH.CENTER: TA_CENTER,
            WD_ALIGN_PARAGRAPH.RIGHT: TA_RIGHT,
            WD_ALIGN_PARAGRAPH.JUSTIFY: TA_JUSTIFY,
        }
        return alignment_map.get(paragraph.alignment, TA_LEFT)

    def _process_run(self, run):
        """Process a text run and return formatted text"""
        text = run.text
        if not text:
            return ""

        # Handle basic formatting
        if run.bold:
            text = f"<b>{text}</b>"
        if run.italic:
            text = f"<i>{text}</i>"
        if run.underline:
            text = f"<u>{text}</u>"

        # Handle font size
        if run.font.size:
            size = run.font.size.pt
            text = f'<font size="{size}">{text}</font>'

        # Handle font color
        if run.font.color and run.font.color.rgb:
            rgb = run.font.color.rgb
            color = f"#{rgb[0]:02x}{rgb[1]:02x}{rgb[2]:02x}"
            text = f'<font color="{color}">{text}</font>'

        return text

    def _extract_images(self, docx_path):
        """Extract images from DOCX file"""
        doc = Document(docx_path)
        images = []

        for rel in doc.part.rels.values():
            if "image" in rel.target_ref:
                try:
                    image_data = rel.target_part.blob
                    images.append(image_data)
                except Exception as e:
                    logger.warning(f"Could not extract image: {e}")

        return images

    def _process_table(self, table):
        """Convert DOCX table to ReportLab table"""
        data = []
        for row in table.rows:
            row_data = []
            for cell in row.cells:
                cell_text = cell.text
                row_data.append(cell_text)
            data.append(row_data)

        if not data:
            return None

        # Create table with basic styling
        t = Table(data)
        t.setStyle(TableStyle([
            ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
            ('BACKGROUND', (0, 0), (-1, 0), colors.lightgrey),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.black),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, -1), 10),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
            ('TOPPADDING', (0, 0), (-1, -1), 6),
        ]))

        return t

    def convert(self, docx_path, pdf_path, progress_callback=None):
        """
        Convert DOCX to PDF

        Args:
            docx_path: Path to input DOCX file
            pdf_path: Path to output PDF file
            progress_callback: Optional callback function for progress updates

        Returns:
            bool: True if conversion successful, False otherwise
        """
        try:
            logger.info(f"Starting conversion: {docx_path} -> {pdf_path}")

            if progress_callback:
                progress_callback(0, "Loading document...")

            # Load the DOCX document
            doc = Document(docx_path)

            # Create PDF
            pdf = SimpleDocTemplate(
                pdf_path,
                pagesize=letter,
                rightMargin=72,
                leftMargin=72,
                topMargin=72,
                bottomMargin=72
            )

            story = []
            total_elements = len(doc.paragraphs) + len(doc.tables)
            processed = 0

            if progress_callback:
                progress_callback(10, "Processing content...")

            # Process paragraphs and tables in order
            for element in doc.element.body:
                if element.tag.endswith('p'):  # Paragraph
                    # Find the corresponding paragraph object
                    for para in doc.paragraphs:
                        if para._element == element:
                            text_content = ""
                            for run in para.runs:
                                text_content += self._process_run(run)

                            if text_content.strip():
                                # Create style for this paragraph
                                style = ParagraphStyle(
                                    f'para_{processed}',
                                    parent=self.styles['Normal'],
                                    alignment=self._get_alignment(para),
                                    fontSize=12,
                                    leading=14,
                                    spaceAfter=6,
                                )

                                p = Paragraph(text_content, style)
                                story.append(p)
                            else:
                                story.append(Spacer(1, 0.2*inch))

                            processed += 1
                            if progress_callback and total_elements > 0:
                                progress = 10 + int((processed / total_elements) * 70)
                                progress_callback(progress, f"Processing element {processed}/{total_elements}")
                            break

                elif element.tag.endswith('tbl'):  # Table
                    # Find the corresponding table object
                    for tbl in doc.tables:
                        if tbl._element == element:
                            table = self._process_table(tbl)
                            if table:
                                story.append(table)
                                story.append(Spacer(1, 0.2*inch))

                            processed += 1
                            if progress_callback and total_elements > 0:
                                progress = 10 + int((processed / total_elements) * 70)
                                progress_callback(progress, f"Processing element {processed}/{total_elements}")
                            break

            # Handle images
            if progress_callback:
                progress_callback(85, "Processing images...")

            images = self._extract_images(docx_path)
            for idx, img_data in enumerate(images):
                try:
                    img = Image(BytesIO(img_data), width=4*inch, height=3*inch)
                    story.append(img)
                    story.append(Spacer(1, 0.2*inch))
                except Exception as e:
                    logger.warning(f"Could not add image {idx}: {e}")

            # Build PDF
            if progress_callback:
                progress_callback(90, "Building PDF...")

            pdf.build(story)

            if progress_callback:
                progress_callback(100, "Conversion complete!")

            logger.info(f"Conversion successful: {pdf_path}")
            return True

        except Exception as e:
            logger.error(f"Conversion failed: {e}", exc_info=True)
            if progress_callback:
                progress_callback(-1, f"Error: {str(e)}")
            return False

    def batch_convert(self, file_pairs, progress_callback=None):
        """
        Convert multiple DOCX files to PDF

        Args:
            file_pairs: List of tuples [(docx_path, pdf_path), ...]
            progress_callback: Optional callback for overall progress

        Returns:
            dict: Results with success/failure counts
        """
        results = {
            'total': len(file_pairs),
            'successful': 0,
            'failed': 0,
            'errors': []
        }

        for idx, (docx_path, pdf_path) in enumerate(file_pairs):
            try:
                if progress_callback:
                    overall_progress = int((idx / len(file_pairs)) * 100)
                    progress_callback(overall_progress, f"Converting {idx+1}/{len(file_pairs)}")

                success = self.convert(docx_path, pdf_path)

                if success:
                    results['successful'] += 1
                else:
                    results['failed'] += 1
                    results['errors'].append((docx_path, "Conversion failed"))

            except Exception as e:
                results['failed'] += 1
                results['errors'].append((docx_path, str(e)))
                logger.error(f"Error converting {docx_path}: {e}")

        if progress_callback:
            progress_callback(100, "Batch conversion complete!")

        return results
