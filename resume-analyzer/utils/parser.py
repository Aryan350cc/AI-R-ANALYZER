"""
PDF text extraction utilities using PyMuPDF (fitz)
"""
import fitz
import logging

logger = logging.getLogger(__name__)


def extract_text(pdf_file):
    """
    Extract text from a PDF file using PyMuPDF
    
    Args:
        pdf_file: File path (str) or file-like object
        
    Returns:
        str: Extracted text
        
    Raises:
        ValueError: If PDF cannot be parsed or is empty
    """
    try:
        # Handle file-like objects (from Streamlit upload)
        if hasattr(pdf_file, 'read'):
            pdf_file.seek(0)
            pdf_bytes = pdf_file.read()
            doc = fitz.open(stream=pdf_bytes, filetype="pdf")
        else:
            doc = fitz.open(pdf_file)
        
        if doc.page_count == 0:
            raise ValueError("PDF file is empty (no pages)")
        
        text = ""
        for page_num, page in enumerate(doc):
            try:
                page_text = page.get_text()
                if page_text.strip():
                    text += page_text
                else:
                    logger.warning(f"Page {page_num + 1} extracted no text")
            except Exception as page_error:
                logger.warning(f"Error extracting text from page {page_num + 1}: {page_error}")
                continue
        
        doc.close()
        
        if not text.strip():
            raise ValueError("No text could be extracted from the PDF. Please ensure the PDF contains readable text.")
        
        logger.info(f"Successfully extracted {len(text)} characters from PDF")
        return text
        
    except fitz.FileError as fe:
        logger.error(f"PDF file error: {str(fe)}")
        raise ValueError("Invalid PDF file. Please upload a valid PDF document.")
    except Exception as e:
        logger.error(f"Error parsing PDF: {str(e)}")
        raise ValueError(f"Error processing PDF: {str(e)}")


def extract_pages(pdf_file):
    """
    Extract text page by page from PDF
    
    Args:
        pdf_file: File path or file-like object
        
    Returns:
        list: List of page texts
    """
    try:
        if hasattr(pdf_file, 'read'):
            pdf_file.seek(0)
            pdf_bytes = pdf_file.read()
            doc = fitz.open(stream=pdf_bytes, filetype="pdf")
        else:
            doc = fitz.open(pdf_file)
        
        pages = [page.get_text() for page in doc]
        doc.close()
        return pages
    except Exception as e:
        print(f"Error parsing PDF pages: {e}")
        return []


# Legacy class interface for backward compatibility
class PDFParser:
    """Extract text from PDF files"""
    
    @staticmethod
    def extract_from_pdf(pdf_file):
        """Extract text from a PDF file"""
        return extract_text(pdf_file)
    
    @staticmethod
    def extract_pages(pdf_file):
        """Extract text page by page from PDF"""
        return extract_pages(pdf_file)
