#!/usr/bin/env python3
"""
Convert all CSV files in the current directory to Markdown table format.
Each CSV file will be converted to a .md file with the same name.
"""

import csv
import os
from pathlib import Path


def csv_to_markdown_table(csv_file_path):
    """
    Convert a CSV file to a Markdown table format.
    
    Args:
        csv_file_path: Path to the CSV file
        
    Returns:
        str: Markdown table as a string
    """
    markdown_lines = []
    
    with open(csv_file_path, 'r', encoding='utf-8') as csvfile:
        # Use csv.reader to properly handle quoted fields and commas within fields
        reader = csv.reader(csvfile)
        
        rows = list(reader)
        if not rows:
            return ""
        
        # First row is the header
        header = rows[0]
        
        # Create header row
        markdown_lines.append("| " + " | ".join(header) + " |")
        
        # Create separator row
        markdown_lines.append("|" + "|".join(["----" for _ in header]) + "|")
        
        # Create data rows
        for row in rows[1:]:
            # Ensure row has the same number of columns as header (pad with empty strings if needed)
            while len(row) < len(header):
                row.append("")
            # Truncate if row has more columns than header
            row = row[:len(header)]
            markdown_lines.append("| " + " | ".join(row) + " |")
    
    return "\n".join(markdown_lines)


def convert_all_csv_files():
    """
    Find all CSV files in the current directory and convert them to Markdown.
    """
    # Get the directory where this script is located
    script_dir = Path(__file__).parent
    
    # Find all CSV files in the script directory
    csv_files = list(script_dir.glob("*.csv"))
    
    if not csv_files:
        print(f"No CSV files found in {script_dir}")
        return
    
    print(f"Found {len(csv_files)} CSV file(s) to convert:")
    
    for csv_file in csv_files:
        print(f"  - {csv_file.name}")
        
        # Generate output filename (same name, .md extension)
        md_file = csv_file.with_suffix('.md')
        
        try:
            # Convert CSV to Markdown
            markdown_content = csv_to_markdown_table(csv_file)
            
            # Write to .md file
            with open(md_file, 'w', encoding='utf-8') as f:
                f.write(markdown_content)
            
            print(f"    ✓ Converted to {md_file.name}")
            
        except Exception as e:
            print(f"    ✗ Error converting {csv_file.name}: {e}")
    
    print("\nConversion complete!")


if __name__ == "__main__":
    convert_all_csv_files()
