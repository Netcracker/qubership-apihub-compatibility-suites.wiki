#!/usr/bin/env python3
"""
Demo script to demonstrate the CSV/Markdown conversion workflow.
This script shows the complete round-trip conversion process and verifies
that the generated MD file is identical to the original.

Author: Felipe Rocha Tanabe
Email: felipe.tanabe@netcracker.com

AI Assistant: Cursor AI (Claude Sonnet 4.5)
Development Date: 2026-01-22
"""

import sys
import os
from pathlib import Path
import subprocess
import difflib

# Colors for terminal output
class Colors:
    HEADER = '\033[95m'
    OKBLUE = '\033[94m'
    OKCYAN = '\033[96m'
    OKGREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'


def print_header(text):
    """Print a formatted header."""
    print(f"\n{Colors.HEADER}{Colors.BOLD}{'='*70}{Colors.ENDC}")
    print(f"{Colors.HEADER}{Colors.BOLD}{text.center(70)}{Colors.ENDC}")
    print(f"{Colors.HEADER}{Colors.BOLD}{'='*70}{Colors.ENDC}\n")


def print_step(step_num, text):
    """Print a formatted step."""
    print(f"{Colors.OKCYAN}{Colors.BOLD}Step {step_num}:{Colors.ENDC} {Colors.OKBLUE}{text}{Colors.ENDC}")


def print_success(text):
    """Print a success message."""
    print(f"{Colors.OKGREEN}✓ {text}{Colors.ENDC}")


def print_info(text):
    """Print an info message."""
    print(f"{Colors.OKBLUE}ℹ {text}{Colors.ENDC}")


def print_warning(text):
    """Print a warning message."""
    print(f"{Colors.WARNING}⚠ {text}{Colors.ENDC}")


def print_error(text):
    """Print an error message."""
    print(f"{Colors.FAIL}✗ {text}{Colors.ENDC}")


def run_script(script_name):
    """Run a conversion script and capture output."""
    print_info(f"Running {script_name}...")
    try:
        result = subprocess.run(
            [sys.executable, script_name],
            capture_output=True,
            text=True,
            cwd=Path(__file__).parent
        )
        if result.returncode == 0:
            print(result.stdout)
            return True
        else:
            print_error(f"Script failed: {result.stderr}")
            return False
    except Exception as e:
        print_error(f"Error running script: {e}")
        return False


def compare_files(file1_path, file2_path):
    """Compare two files and show differences."""
    try:
        with open(file1_path, 'r', encoding='utf-8') as f1:
            content1 = f1.readlines()
        with open(file2_path, 'r', encoding='utf-8') as f2:
            content2 = f2.readlines()
        
        if content1 == content2:
            return True, []
        else:
            diff = list(difflib.unified_diff(
                content1, content2,
                fromfile=str(file1_path),
                tofile=str(file2_path),
                lineterm=''
            ))
            return False, diff
    except Exception as e:
        print_error(f"Error comparing files: {e}")
        return False, []


def show_file_preview(file_path, num_lines=10):
    """Show a preview of a file."""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            lines = f.readlines()
            print(f"\n{Colors.OKCYAN}Preview of {file_path.name} (first {min(num_lines, len(lines))} lines):{Colors.ENDC}")
            print(f"{Colors.OKBLUE}{'-'*70}{Colors.ENDC}")
            for i, line in enumerate(lines[:num_lines], 1):
                print(f"{i:3}: {line.rstrip()}")
            if len(lines) > num_lines:
                print(f"{Colors.OKBLUE}... ({len(lines) - num_lines} more lines){Colors.ENDC}")
            print(f"{Colors.OKBLUE}{'-'*70}{Colors.ENDC}\n")
    except Exception as e:
        print_error(f"Error reading file: {e}")


def main():
    """Main demonstration function."""
    script_dir = Path(__file__).parent
    
    # Use Schema-Changes.md as demo file (it has content beyond just the table)
    demo_file = "Schema-Changes"
    original_md = script_dir / f"{demo_file}.md"
    csv_file = script_dir / f"{demo_file}.csv"
    generated_md = script_dir / f"{demo_file}.md"
    template_file = script_dir / f"{demo_file}_template.md"
    
    # Backup original MD file
    backup_md = script_dir / f"{demo_file}_original_backup.md"
    
    print_header("CSV/Markdown Conversion Scripts - DEMONSTRATION")
    
    print_info("This demo will show the complete round-trip conversion process:")
    print("  1. Convert Markdown → CSV")
    print("  2. Show the generated CSV structure")
    print("  3. Convert CSV → Markdown")
    print("  4. Verify the generated MD is identical to the original")
    print(f"\n{Colors.BOLD}Demo file: {demo_file}.md{Colors.ENDC}\n")
    
    input(f"{Colors.WARNING}Press Enter to start the demonstration...{Colors.ENDC}")
    
    # Step 1: Backup original file
    print_step(1, "Backing up original Markdown file")
    try:
        import shutil
        shutil.copy2(original_md, backup_md)
        print_success(f"Original file backed up to {backup_md.name}")
    except Exception as e:
        print_error(f"Could not create backup: {e}")
        return
    
    # Step 2: Show original MD file
    print_step(2, "Showing original Markdown file structure")
    show_file_preview(original_md, 20)
    
    input(f"{Colors.WARNING}Press Enter to continue...{Colors.ENDC}")
    
    # Step 3: Convert MD to CSV
    print_step(3, "Converting Markdown to CSV")
    if not run_script("__Script_convert_md_to_csv.py"):
        print_error("Conversion failed!")
        return
    
    if not csv_file.exists():
        print_error(f"CSV file {csv_file.name} was not created!")
        return
    
    print_success(f"CSV file created: {csv_file.name}")
    
    # Step 4: Show CSV structure
    print_step(4, "Showing CSV file structure")
    show_file_preview(csv_file, 5)
    
    print_info("Notice the first row contains:")
    print("  - Label: 'Column names to be included in the MD Table (comma-separated)'")
    print("  - Original column names (comma-separated)")
    print("\nThis allows the script to filter out any columns added during CSV editing.")
    
    if template_file.exists():
        print_success(f"Template file created: {template_file.name}")
        print_info("This template preserves content before and after the table.")
        show_file_preview(template_file, 15)
    
    input(f"{Colors.WARNING}Press Enter to continue...{Colors.ENDC}")
    
    # Step 5: Convert CSV back to MD
    print_step(5, "Converting CSV back to Markdown")
    if not run_script("__Script_convert_csv_to_md.py"):
        print_error("Conversion failed!")
        return
    
    if not generated_md.exists():
        print_error(f"Markdown file {generated_md.name} was not created!")
        return
    
    print_success(f"Markdown file regenerated: {generated_md.name}")
    
    # Step 6: Compare files
    print_step(6, "Comparing original and generated Markdown files")
    print_info("Checking if the generated file is identical to the original...")
    
    are_identical, diff = compare_files(backup_md, generated_md)
    
    if are_identical:
        print_success("FILES ARE IDENTICAL! ✓")
        print_success("The round-trip conversion preserved the original file perfectly.")
    else:
        print_warning("Files have differences:")
        print(f"{Colors.WARNING}Showing differences:{Colors.ENDC}")
        for line in diff[:50]:  # Show first 50 lines of diff
            if line.startswith('+'):
                print(f"{Colors.OKGREEN}{line}{Colors.ENDC}")
            elif line.startswith('-'):
                print(f"{Colors.FAIL}{line}{Colors.ENDC}")
            else:
                print(line)
        if len(diff) > 50:
            print(f"{Colors.WARNING}... ({len(diff) - 50} more differences){Colors.ENDC}")
    
    # Step 7: Show generated MD preview
    print_step(7, "Showing generated Markdown file structure")
    show_file_preview(generated_md, 20)
    
    # Summary
    print_header("DEMONSTRATION SUMMARY")
    
    print(f"{Colors.BOLD}What we demonstrated:{Colors.ENDC}")
    print("  ✓ Markdown tables can be converted to CSV format")
    print("  ✓ CSV files include metadata to preserve column structure")
    print("  ✓ Template files preserve document content beyond tables")
    print("  ✓ CSV files can be converted back to Markdown")
    print("  ✓ The round-trip conversion preserves the original file")
    
    if are_identical:
        print(f"\n{Colors.OKGREEN}{Colors.BOLD}✓ VERIFICATION PASSED{Colors.ENDC}")
        print(f"{Colors.OKGREEN}The generated Markdown file is identical to the original!{Colors.ENDC}")
    else:
        print(f"\n{Colors.WARNING}{Colors.BOLD}⚠ VERIFICATION FAILED{Colors.ENDC}")
        print(f"{Colors.WARNING}The files have differences. Please review.{Colors.ENDC}")
    
    print(f"\n{Colors.OKBLUE}Files created during demo:{Colors.ENDC}")
    print(f"  - {csv_file.name}")
    if template_file.exists():
        print(f"  - {template_file.name}")
    print(f"  - {backup_md.name} (backup of original)")
    
    print(f"\n{Colors.OKCYAN}To clean up demo files, you can delete:{Colors.ENDC}")
    print(f"  - {csv_file.name}")
    print(f"  - {template_file.name if template_file.exists() else '(none)'}")
    print(f"  - {backup_md.name}")
    print(f"  - {generated_md.name} (restore from {backup_md.name} if needed)")
    
    print(f"\n{Colors.HEADER}{'='*70}{Colors.ENDC}\n")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n\n{Colors.WARNING}Demo interrupted by user.{Colors.ENDC}")
        sys.exit(0)
    except Exception as e:
        print_error(f"Unexpected error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
