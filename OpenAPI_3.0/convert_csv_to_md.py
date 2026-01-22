#!/usr/bin/env python3
"""
Convert all CSV files in the current directory to Markdown table format.
Each CSV file will be converted to a .md file with the same name.
If a template file exists (with _template suffix), it will be used as base
and the table will be inserted at the placeholder location.
"""

import csv
import io
from pathlib import Path

# Placeholder that was used in templates
TABLE_PLACEHOLDER = "{{TABLE_PLACEHOLDER}}"


def csv_to_markdown_table(csv_file_path):
    """
    Convert a CSV file to a Markdown table format.
    
    The CSV file should have:
    - First row: auxiliary row with original headers (comma-separated in a single cell)
    - Second row: current header row
    - Remaining rows: data rows
    
    Only columns present in the first row (original headers) will be included in the table.
    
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
        if not rows or len(rows) < 2:
            return ""
        
        # First row contains the original headers (comma-separated in a single cell)
        # The CSV reader reads it as a single cell, so we need to parse it
        if len(rows[0]) == 1:
            # Single cell with comma-separated headers
            original_headers_str = rows[0][0]
            # Split by comma, preserving empty strings (for empty columns)
            # Use csv.reader on the string to handle proper CSV parsing
            header_reader = csv.reader(io.StringIO(original_headers_str))
            original_headers = list(next(header_reader))
            original_headers = [h.strip() for h in original_headers]
        else:
            # Already split (shouldn't happen, but handle it)
            original_headers = [h.strip() for h in rows[0]]
        
        # Second row is the current header
        current_header = rows[1]
        
        # Determine which columns to use based on original headers
        # Map original header names to their positions in the current header
        column_indices = []
        used_indices = set()  # Track used indices to handle duplicate headers
        
        for orig_header in original_headers:
            # Find the index in current_header, avoiding duplicates
            found = False
            for idx, curr_header in enumerate(current_header):
                if curr_header.strip() == orig_header and idx not in used_indices:
                    column_indices.append(idx)
                    used_indices.add(idx)
                    found = True
                    break
            if not found:
                # Original header not found in current header, skip it
                pass
        
        # If no original headers found or mapping failed, use all columns from current header
        if not column_indices:
            column_indices = list(range(len(current_header)))
            original_headers = current_header
        
        # Extract only the columns that match original headers
        header_to_use = [current_header[i] if i < len(current_header) else "" for i in column_indices]
        
        # Create header row
        markdown_lines.append("| " + " | ".join(header_to_use) + " |")
        
        # Create separator row (with proper spacing)
        markdown_lines.append("| " + " | ".join(["----" for _ in header_to_use]) + " |")
        
        # Create data rows
        for row in rows[2:]:  # Skip auxiliary row and header row
            # Extract only the columns that match original headers
            row_data = [row[i] if i < len(row) else "" for i in column_indices]
            markdown_lines.append("| " + " | ".join(row_data) + " |")
    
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
        
        # Check if template exists
        template_file = csv_file.parent / f"{csv_file.stem}_template.md"
        template_exists = template_file.exists()
        
        try:
            # Convert CSV to Markdown table
            markdown_table = csv_to_markdown_table(csv_file)
            
            if not markdown_table:
                print(f"    [WARNING] No data found in {csv_file.name}")
                continue
            
            if template_exists:
                # Read template and replace placeholder with table
                with open(template_file, 'r', encoding='utf-8') as f:
                    template_content = f.read()
                
                # Replace placeholder with the table
                if TABLE_PLACEHOLDER in template_content:
                    final_content = template_content.replace(TABLE_PLACEHOLDER, markdown_table)
                    print(f"    [INFO] Using template: {template_file.name}")
                else:
                    # Placeholder not found, append table at the end
                    final_content = template_content.rstrip() + "\n\n" + markdown_table
                    print(f"    [WARNING] Placeholder not found in template, appending table")
            else:
                # No template, just use the table
                final_content = markdown_table
            
            # Write to .md file
            with open(md_file, 'w', encoding='utf-8') as f:
                f.write(final_content)
            
            print(f"    [OK] Converted to {md_file.name}")
            
        except Exception as e:
            print(f"    [ERROR] Error converting {csv_file.name}: {e}")
            import traceback
            traceback.print_exc()
    
    print("\nConversion complete!")


if __name__ == "__main__":
    convert_all_csv_files()
