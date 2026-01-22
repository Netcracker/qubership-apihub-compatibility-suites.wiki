#!/usr/bin/env python3
"""
Convert all Markdown table files in the current directory to CSV format.
Each .md file will be converted to a .csv file with the same name.
"""

import csv
import re
from pathlib import Path


def markdown_table_to_csv(md_file_path):
    """
    Convert a Markdown table file to CSV format.
    
    Args:
        md_file_path: Path to the Markdown file
        
    Returns:
        list: List of rows (each row is a list of cells)
    """
    rows = []
    
    with open(md_file_path, 'r', encoding='utf-8') as mdfile:
        for line in mdfile:
            line = line.strip()
            
            # Skip empty lines
            if not line:
                continue
            
            # Only process lines that look like table rows (start and end with |)
            if line.startswith('|') and line.endswith('|'):
                # Remove leading and trailing pipes
                line = line[1:-1].strip()
                
                # Split by | and clean up each cell
                cells = [cell.strip() for cell in line.split('|')]
                
                # Skip separator rows (rows that contain only dashes and spaces)
                if all(re.match(r'^[\s-]+$', cell) for cell in cells):
                    continue
                
                # Remove empty cells at the beginning/end if any
                while cells and not cells[0]:
                    cells.pop(0)
                while cells and not cells[-1]:
                    cells.pop()
                
                if cells:  # Only add non-empty rows
                    rows.append(cells)
    
    return rows


def convert_all_md_files():
    """
    Find all Markdown files in the current directory and convert them to CSV.
    """
    # Get the directory where this script is located
    script_dir = Path(__file__).parent
    
    # Find all .md files in the script directory
    md_files = list(script_dir.glob("*.md"))
    
    if not md_files:
        print(f"No Markdown files found in {script_dir}")
        return
    
    print(f"Found {len(md_files)} Markdown file(s) to convert:")
    
    for md_file in md_files:
        print(f"  - {md_file.name}")
        
        # Generate output filename (same name, .csv extension)
        csv_file = md_file.with_suffix('.csv')
        
        try:
            # Convert Markdown table to list of rows
            rows = markdown_table_to_csv(md_file)
            
            if not rows:
                print(f"    [WARNING] No table data found in {md_file.name}")
                continue
            
            # Write to CSV file
            with open(csv_file, 'w', encoding='utf-8', newline='') as f:
                writer = csv.writer(f)
                writer.writerows(rows)
            
            print(f"    [OK] Converted to {csv_file.name} ({len(rows)} rows)")
            
        except Exception as e:
            print(f"    [ERROR] Error converting {md_file.name}: {e}")
    
    print("\nConversion complete!")


if __name__ == "__main__":
    convert_all_md_files()
