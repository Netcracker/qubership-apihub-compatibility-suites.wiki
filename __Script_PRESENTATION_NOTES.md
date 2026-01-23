# CSV/Markdown Conversion Scripts - Presentation Notes

**Author:** Felipe Rocha Tanabe  
**Email:** felipe.tanabe@netcracker.com  
**Date:** 2026-01-22

---

## Slide 1: Title Slide

**Title:** CSV/Markdown Conversion Scripts  
**Subtitle:** Automated Workflow for Document Management

**Speaker Notes:**
- Welcome everyone
- Today I'll demonstrate a solution we've developed to streamline our documentation workflow
- This tool allows seamless conversion between Markdown and CSV formats while preserving document structure

---

## Slide 2: Problem Statement

**Title:** The Challenge

**Content:**
- We have Markdown documentation with complex tables
- Need to edit tables in spreadsheet tools (Excel, Google Sheets)
- Must preserve document structure (headers, text, formatting)
- Need to ensure round-trip conversion accuracy

**Speaker Notes:**
- Many of us work with Markdown documentation that contains tables
- Editing tables directly in Markdown is cumbersome
- We prefer using Excel or similar tools for data manipulation
- But we need to maintain the original document structure
- The challenge: How do we convert back and forth without losing information?

---

## Slide 3: Solution Overview

**Title:** Our Solution

**Content:**
- **Bidirectional Conversion:** MD ↔ CSV
- **Template System:** Preserves content beyond tables
- **Column Filtering:** Maintains original structure
- **Configuration-Based:** Select which files to process

**Speaker Notes:**
- We've developed Python scripts that solve this problem
- Two-way conversion: Markdown to CSV and back
- Smart template system that preserves everything outside tables
- Intelligent column filtering ensures only original columns are included
- Configurable to process specific files or all files

---

## Slide 4: Key Features

**Title:** Key Features

**Content:**

1. **Template Support**
   - Automatically creates templates for files with content beyond tables
   - Preserves headers, descriptions, and formatting

2. **Column Structure Preservation**
   - CSV files include metadata row with original column names
   - Filters out columns added during CSV editing

3. **Empty Column Handling**
   - Correctly preserves empty columns in tables
   - Maintains table alignment

4. **Configuration Management**
   - JSON-based configuration file
   - Easy to customize which files are processed
   - Table format options (max_width or compact)

**Speaker Notes:**
- Let me highlight the key features that make this solution robust
- Template system is crucial - it means we don't lose any content
- The metadata row in CSV is the secret sauce - it remembers original structure
- Even handles edge cases like empty columns
- Configuration makes it flexible for different use cases
- Table formatting can be customized to match your preferences

---

## Slide 5: How It Works - Part 1

**Title:** Conversion Process: MD → CSV

**Content:**

**Step 1:** Extract table from Markdown file
- Identifies table boundaries
- Preserves all columns, including empty ones

**Step 2:** Create CSV with metadata
- First row: Label + original column names
- Second row: Current headers
- Remaining rows: Data

**Step 3:** Generate template (if needed)
- For files with content beyond table
- Replaces table with placeholder

**Speaker Notes:**
- Let's walk through the conversion process
- First, the script finds the table in the Markdown file
- It creates a special CSV structure with metadata
- If there's content before or after the table, a template is created
- This template will be used later when converting back

---

## Slide 6: How It Works - Part 2

**Title:** Conversion Process: CSV → MD

**Content:**

**Step 1:** Read CSV metadata
- Extracts original column names from first row
- Identifies which columns to include

**Step 2:** Filter columns
- Only includes columns from original structure
- Ignores any columns added during CSV editing

**Step 3:** Generate Markdown
- Uses template if available
- Inserts table at placeholder location
- Preserves all original formatting

**Speaker Notes:**
- When converting back, the script is smart
- It reads the metadata to know which columns are original
- Any columns you added in Excel are automatically filtered out
- If a template exists, it uses it to restore the full document structure
- The result is a Markdown file that matches the original

---

## Slide 7: CSV File Structure

**Title:** Understanding the CSV Format

**Content:**

```
Row 1: [Label, "Original,Column,Names,Comma,Separated"]
Row 2: [Header1, Header2, Header3, ...]
Row 3: [Data1, Data2, Data3, ...]
...
```

**Key Points:**
- First row is metadata (not data)
- Second row contains actual headers
- Original column names preserved in metadata
- This enables column filtering on conversion back

**Speaker Notes:**
- The CSV structure is unique
- First row is special - it's metadata, not data
- Contains a label and the original column names
- This is what allows us to filter out added columns
- When you open in Excel, you'll see this first row
- You can add columns, but they won't be included when converting back

---

## Slide 8: Template System

**Title:** Template Files

**Content:**

**When Created:**
- Files with content before table (headers, descriptions)
- Files with content after table (notes, references)

**Template Format:**
```
# Document Title

## Introduction
Some text here...

{{TABLE_PLACEHOLDER}}

## Conclusion
More text here...
```

**Speaker Notes:**
- Templates are automatically created when needed
- They preserve everything except the table
- The table is replaced with a placeholder
- When converting back, the table is inserted at the placeholder
- This ensures the document structure is perfectly preserved

---

## Slide 9: Configuration

**Title:** Configuration File

**Content:**

**File:** `__Script_config.json`

**Options:**
```json
{
  "files_to_process": ["all"],
  "table_format": "max_width"
}
```

or

```json
{
  "files_to_process": [
    "Schema-Changes",
    "General-Operation-Parameters"
  ],
  "table_format": "compact"
}
```

**Table Format Options:**
- **`max_width`** (default): Column widths match content width (preserves original formatting)
- **`compact`**: Minimal-width tables for more compact output

**Speaker Notes:**
- Configuration is simple JSON
- Can process all files or specific ones
- File names without extensions
- Case-sensitive matching
- Table format can be customized: max_width for original style, compact for space-efficient
- Easy to update as needed

---

## Slide 10: Live Demonstration

**Title:** Live Demo

**Content:**
- Running the conversion scripts
- Showing the conversion process
- Verifying round-trip accuracy

**Speaker Notes:**
- Now let's see it in action
- I'll run the conversion scripts
- Watch as we convert a file and verify it's identical
- This will show the complete workflow

**[RUN CONVERSION SCRIPTS HERE]**

---

## Slide 11: Demo Results

**Title:** Verification Results

**Content:**
- ✓ Original file converted to CSV
- ✓ CSV structure verified
- ✓ Template file created
- ✓ CSV converted back to MD
- ✓ **FILES ARE IDENTICAL**

**Speaker Notes:**
- As you can see, the verification passed
- The generated file is byte-for-byte identical to the original
- This proves the round-trip conversion works perfectly
- No data loss, no structure changes

---

## Slide 12: Use Cases

**Title:** When to Use This Tool

**Content:**

1. **Bulk Data Editing**
   - Edit multiple rows in Excel
   - Apply formulas and calculations
   - Convert back to Markdown

2. **Data Analysis**
   - Export to CSV for analysis
   - Use Excel/Google Sheets tools
   - Import results back

3. **Collaborative Editing**
   - Team members edit CSV files
   - Merge changes easily
   - Convert back to documentation

4. **Data Migration**
   - Convert between formats
   - Maintain structure integrity
   - Preserve all metadata

**Speaker Notes:**
- This tool is useful in many scenarios
- Bulk editing is much easier in Excel
- Data analysis tools work better with CSV
- Collaborative editing becomes simpler
- Format conversion is seamless

---

## Slide 13: Benefits

**Title:** Key Benefits

**Content:**

✅ **Time Savings**
- Faster bulk editing
- Faster data manipulation
- Automated conversion

✅ **Accuracy**
- No manual copy-paste errors
- Preserved structure
- Verified round-trip conversion

✅ **Flexibility**
- Use preferred tools (Excel, etc.)
- Maintain Markdown format
- Best of both worlds

✅ **Reliability**
- Automated process
- Consistent results
- Error handling built-in

**Speaker Notes:**
- Let's talk about the benefits
- Saves significant time
- Eliminates human error
- Gives us flexibility to use the right tool for the job
- Reliable and consistent

---

## Slide 14: Technical Details

**Title:** Technical Implementation

**Content:**

**Language:** Python 3  
**Dependencies:** Standard library only  
**Files:**
- `__Script_convert_md_to_csv.py`
- `__Script_convert_csv_to_md.py`
- `__Script_config.json`
- `__Script_README.md`

**Features:**
- Handles empty columns
- Preserves special characters
- UTF-8 encoding support
- Error handling and logging

**Speaker Notes:**
- Built with Python 3
- No external dependencies needed
- Uses only standard library
- All files prefixed with `__Script_` for easy identification
- Handles edge cases like empty columns and special characters
- Full UTF-8 support for international characters

---

## Slide 15: How to Use

**Title:** Getting Started

**Content:**

**Method 1: Right-Click in Cursor**
1. Right-click script file
2. Select "Run Python File in Terminal"

**Method 2: Terminal**
```bash
python __Script_convert_md_to_csv.py
python __Script_convert_csv_to_md.py
```

**Method 3: Command Palette**
1. Press **`Ctrl+Shift+P`** (or `Cmd+Shift+P` on Mac) to open Command Palette
2. Type **"Python: Run Python File in Terminal"**
3. Select the script file when prompted

**Speaker Notes:**
- Very easy to use
- Three methods available
- Right-click is the simplest
- Terminal gives more control
- Command Palette provides quick access

---

## Slide 16: Best Practices

**Title:** Best Practices

**Content:**

1. **Backup First**
   - Scripts create backups automatically
   - Always verify before committing

2. **Use Configuration**
   - Specify files to process
   - Avoid processing unnecessary files

3. **Review CSV Structure**
   - Understand the metadata row
   - Don't modify the first row

4. **Test Round-Trip**
   - Verify conversion works
   - Check file integrity

**Speaker Notes:**
- Some best practices to follow
- Always good to have backups
- Use configuration to be selective
- Understand the CSV structure
- Test the round-trip to ensure it works

---

## Slide 17: Troubleshooting

**Title:** Common Issues & Solutions

**Content:**

**Issue:** Script not found
- **Solution:** Ensure you're in the project root directory

**Issue:** Config file not found
- **Solution:** Script processes all files by default (creates config if needed)

**Issue:** No tables found
- **Solution:** Check Markdown file has properly formatted tables

**Issue:** Column mismatch
- **Solution:** Ensure CSV maintains the auxiliary row structure

**Speaker Notes:**
- Common issues and how to solve them
- Most are straightforward
- Scripts provide helpful error messages
- README has detailed troubleshooting section

---

## Slide 18: Future Enhancements

**Title:** Potential Improvements

**Content:**

- **Batch Processing:** Process multiple directories
- **Validation:** Schema validation for CSV files
- **Diff View:** Show differences between versions
- **Integration:** Git hooks for automatic conversion
- **UI:** Graphical interface for non-technical users

**Speaker Notes:**
- Ideas for future improvements
- Open to suggestions from the team
- Current version covers our immediate needs
- Can be extended as requirements evolve

---

## Slide 19: Q&A

**Title:** Questions & Answers

**Content:**
- Open floor for questions
- Discussion time
- Feedback welcome

**Speaker Notes:**
- Now I'll take questions
- Feel free to ask about any aspect
- Feedback is welcome
- We can discuss use cases specific to your work

---

## Slide 20: Contact & Resources

**Title:** Resources

**Content:**

**Documentation:**
- `__Script_README.md` - Complete documentation

**Contact:**
- **Felipe Rocha Tanabe**
- felipe.tanabe@netcracker.com

**Files Location:**
- All scripts in project root
- Prefixed with `__Script_` for easy identification

**Speaker Notes:**
- All documentation is available
- README has complete details
- Feel free to reach out with questions
- Scripts are in the project root

---

## Slide 21: Thank You

**Title:** Thank You!

**Content:**
- Questions?
- Feedback welcome
- Ready to use!

**Speaker Notes:**
- Thank you for your attention
- Scripts are ready to use
- Looking forward to your feedback
- Happy to help with setup or questions

---

## Presentation Tips

1. **Timing:** Allocate 15-20 minutes for presentation + 5-10 minutes for Q&A

2. **Demo Preparation:**
   - Have a sample file ready
   - Ensure Python environment is set up
   - Test the conversion scripts beforehand

3. **Key Points to Emphasize:**
   - Round-trip accuracy (identical files)
   - Template system (preserves structure)
   - Column filtering (smart handling)
   - Ease of use (right-click execution)

4. **Visual Aids:**
   - Show the CSV structure visually
   - Display before/after comparison
   - Highlight the metadata row

5. **Engagement:**
   - Ask about their use cases
   - Invite questions during demo
   - Show enthusiasm for the solution

---

## Additional Notes for Presenter

- **Practice the conversion** - Run the scripts a few times before presenting
- **Have backup slides** - In case conversion doesn't work, have screenshots ready
- **Know your audience** - Adjust technical depth based on audience
- **Time management** - Keep demo focused, don't get sidetracked
- **Confidence** - You built this, show confidence in the solution
