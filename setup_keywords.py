#!/usr/bin/env python3
"""
Tạo file keywords.xlsx với các từ khóa mẫu
"""

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill

def create_keywords_file():
    """Tạo file Excel với keywords"""
    wb = Workbook()
    ws = wb.active
    ws.title = "Keywords"
    
    # Header
    ws['A1'] = 'Keyword'
    ws['A1'].font = Font(bold=True, size=12)
    ws['A1'].fill = PatternFill(start_color="4472C4", end_color="4472C4", fill_type="solid")
    ws['A1'].font = Font(bold=True, color="FFFFFF")
    
    # Sample keywords
    keywords = [
        'Python',
        'JavaScript',
        'Web Development',
        'API',
        'Database',
        'React',
        'Django',
        'Node.js',
        'SQL',
        'Advanced Python Techniques',
        'Full Stack Development',
        'RESTful API Design'
    ]
    
    for idx, keyword in enumerate(keywords, start=2):
        ws[f'A{idx}'] = keyword
    
    # Set column width
    ws.column_dimensions['A'].width = 30
    
    # Save
    wb.save('keywords.xlsx')
    print(f"✅ Tạo file keywords.xlsx với {len(keywords)} từ khóa")

if __name__ == "__main__":
    create_keywords_file()
