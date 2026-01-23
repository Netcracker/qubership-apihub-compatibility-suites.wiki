# CSV/Markdown Conversion Scripts

This repository contains Python scripts for converting between Markdown table format and CSV format, with support for preserving document structure and filtering columns.

## Author Information

**Author:** Felipe Rocha Tanabe  
**Email:** felipe.tanabe@netcracker.com

**AI Assistant:** Cursor AI (Claude Sonnet 4.5)  
**Development Date:** 2026-01-22

## Overview

The conversion scripts provide bidirectional conversion between Markdown tables and CSV files, with the following features:

- **Template Support**: Preserves content before and after tables in Markdown files
- **Column Filtering**: Maintains original column structure even when CSV files are modified
- **Configuration-Based Processing**: Select which files to process via configuration file
- **Empty Column Preservation**: Correctly handles empty columns in tables

## Scripts

### `__Script_convert_md_to_csv.py`

Converts Markdown table files to CSV format.

**Features:**
- Extracts tables from Markdown files
- Creates CSV files with auxiliary metadata row
- Generates template files for files with content beyond just tables
- Filters files based on configuration

**Output Format:**
- First row: Auxiliary row with label and original column names
- Second row: Current header row
- Remaining rows: Data rows

### `__Script_convert_csv_to_md.py`

Converts CSV files back to Markdown table format.

**Features:**
- Converts CSV to Markdown tables
- Uses template files when available
- Filters columns based on original structure (ignores added columns)
- Preserves empty columns

**Input Format:**
- First row: Auxiliary row with label and original column names
- Second row: Current header row
- Remaining rows: Data rows

### `__Script_config.json`

Configuration file that controls which files are processed by the scripts.

## Installation

No additional dependencies are required beyond Python 3 standard library:
- `csv`
- `json`
- `re`
- `pathlib`
- `io`

## Configuration

### Setting Up `__Script_config.json`

The configuration file allows you to control which files are processed:

**Option 1: Process All Files**
```json
{
  "files_to_process": ["all"]
}
```

**Option 2: Process Specific Files**
```json
{
  "files_to_process": [
    "Schema-Changes",
    "General-Operation-Parameters",
    "Operation-Parameters"
  ]
}
```

**Table Format Options:**
```json
{
  "table_format": "max_width"
}
```
or
```json
{
  "table_format": "compact"
}
```

**Important Notes:**
- File names should be specified **without** the `.md` or `.csv` extension
- File names are **case-sensitive** and must match exactly
- Template files (ending with `_template.md`) are automatically excluded
- **`table_format`**: Controls how Markdown tables are formatted when converting CSV to MD
  - **`max_width`** (default): Tables with column widths matching content width (original format)
  - **`compact`**: Minimal-width tables with compact formatting

## Usage in Cursor

### Method 1: Right-Click Execution

1. **Open the script file** in Cursor (`__Script_convert_md_to_csv.py` or `__Script_convert_csv_to_md.py`)
2. **Right-click** on the file in the file explorer
3. Select **"Run Python File in Terminal"** (or similar option depending on your Cursor version)
4. The script will execute and display progress in the terminal

### Method 2: Terminal Command

1. **Open the integrated terminal** in Cursor (`` Ctrl+` `` or `View > Terminal`)
2. **Navigate to the project root** (where the scripts are located)
3. **Run the script:**
   ```bash
   python __Script_convert_md_to_csv.py
   ```
   or
   ```bash
   python __Script_convert_csv_to_md.py
   ```

### Method 3: Command Palette

1. Press **`Ctrl+Shift+P`** (or `Cmd+Shift+P` on Mac) to open Command Palette
2. Type **"Python: Run Python File in Terminal"**
3. Select the script file when prompted

## Usage Examples

### Converting Markdown to CSV

```bash
python __Script_convert_md_to_csv.py
```

**What it does:**
- Finds all `.md` files in the current directory (filtered by config)
- Extracts tables from each file
- Creates corresponding `.csv` files
- Creates `_template.md` files for files with content beyond tables

**Example Output:**
```
Found 5 Markdown file(s) to convert:
  - Schema-Changes.md
    [OK] Converted table to Schema-Changes.csv (166 rows)
    [OK] Created template: Schema-Changes_template.md
  - General-Operation-Parameters.md
    [OK] Converted table to General-Operation-Parameters.csv (60 rows)
    [INFO] File contains only table, no template needed
```

### Converting CSV to Markdown

```bash
python __Script_convert_csv_to_md.py
```

**What it does:**
- Finds all `.csv` files in the current directory (filtered by config)
- Converts CSV tables to Markdown format
- Uses template files when available
- Only includes columns specified in the original structure
- Formats tables according to `table_format` setting in config (default: `max_width`)

**Table Format Options:**
- **`max_width`**: Column widths match content width (preserves original formatting)
- **`compact`**: Minimal-width tables for more compact output

**Example Output:**
```
Found 5 CSV file(s) to convert:
  - Schema-Changes.csv
    [INFO] Using template: Schema-Changes_template.md
    [OK] Converted to Schema-Changes.md
  - General-Operation-Parameters.csv
    [OK] Converted to General-Operation-Parameters.md
```

## CSV File Structure

The CSV files generated by these scripts have a special structure:

### First Row (Auxiliary Row)
- **First cell:** `"Column names to be included in the MD Table (comma-separated)"`
- **Second cell:** Original column names from the Markdown table (comma-separated)

This auxiliary row serves as a snapshot of the original column structure, allowing the script to filter out any columns that were added during CSV editing.

### Second Row
- Contains the current header row (column names)

### Remaining Rows
- Data rows from the table

## Template Files

When a Markdown file contains content before or after the table, a template file is automatically created:

- **Filename:** `{original_filename}_template.md`
- **Content:** Original file content with the table replaced by `{{TABLE_PLACEHOLDER}}`

When converting CSV back to Markdown, if a template file exists, it will be used and the table will be inserted at the placeholder location.

## Workflow Example

1. **Initial Conversion (MD → CSV):**
   ```bash
   python __Script_convert_md_to_csv.py
   ```
   - Creates `Schema-Changes.csv` and `Schema-Changes_template.md`

2. **Edit CSV File:**
   - Open `Schema-Changes.csv` in Excel or any CSV editor
   - Add new columns for your work (e.g., "Notes", "Status")
   - Modify data as needed

3. **Convert Back (CSV → MD):**
   ```bash
   python __Script_convert_csv_to_md.py
   ```
   - Reads the auxiliary row to identify original columns
   - Filters out the added columns ("Notes", "Status")
   - Uses the template to restore the original document structure
   - Generates `Schema-Changes.md` with only the original columns

## Troubleshooting

### Script Not Found
- Ensure you're in the project root directory where the scripts are located
- Check that the script files have the `__Script_` prefix

### Config File Not Found
- If `__Script_config.json` is missing, the script will process all files by default
- Create the config file using the examples above

### No Tables Found
- The script will skip files that don't contain Markdown tables
- Check that your Markdown files have properly formatted tables (using `|` separators)

### Column Mismatch
- Ensure the CSV file maintains the auxiliary row structure
- The first row should have two cells: label and original column names
- The second row should contain the current headers

## Table Formatting

The script supports two table formatting modes controlled by the `table_format` setting in `__Script_config.json`:

### Max Width Format (default)
- Column widths are calculated based on the widest content in each column
- Preserves the original formatting style with proper spacing
- Better readability for tables with varying content lengths
- Example: `| Column 1                               | Column 2 |`

### Compact Format
- Minimal column widths
- More space-efficient
- Better for tables with consistent content lengths
- Example: `| Column 1 | Column 2 |`

## File Naming Convention

All script-related files use the `__Script_` prefix:
- `__Script_convert_md_to_csv.py` - MD to CSV converter
- `__Script_convert_csv_to_md.py` - CSV to MD converter
- `__Script_config.json` - Configuration file
- `__Script_README.md` - This documentation file
