#!/usr/bin/env python3
"""
Convert all CSV files in the current directory to Markdown table format.
Each CSV file will be converted to a .md file with the same name.
If a template file exists (with _template suffix), it will be used as base
and the table will be inserted at the placeholder location.
"""

import csv
from pathlib import Path

# Placeholder that was used in templates
TABLE_PLACEHOLDER = "{{TABLE_PLACEHOLDER}}"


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
        
        # Create separator row (with proper spacing)
        markdown_lines.append("| " + " | ".join(["----" for _ in header]) + " |")
        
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
