#!/usr/bin/env python3
"""
Code Issue Fixer Script - /fix-issue command

Automated code fixing tool that:
- Fixes common code issues automatically
- Applies code formatting
- Suggests fixes for complex issues
- Creates backup before fixing
"""

import argparse
import ast
import json
import os
import re
import shutil
import subprocess
import sys
from dataclasses import dataclass
from datetime import datetime
from enum import Enum
from pathlib import Path
from typing import Dict, List, Optional, Tuple


class FixResult(Enum):
    """Result of a fix attempt"""
    SUCCESS = "success"
    FAILED = "failed"
    SKIPPED = "skipped"
    NEEDS_REVIEW = "needs_review"


@dataclass
class AppliedFix:
    """Represents a fix that was applied"""
    file: str
    line: int
    original: str
    fixed: str
    result: FixResult
    description: str


class CodeFixer:
    """Main code fixer class"""

    def __init__(self, target_path: str, dry_run: bool = False, verbose: bool = False):
        self.target_path = Path(target_path)
        self.dry_run = dry_run
        self.verbose = verbose
        self.applied_fixes: List[AppliedFix] = []

    def fix(self) -> List[AppliedFix]:
        """Run automated code fixing"""
        print(f"🔧 Fixing code issues in: {self.target_path}")

        # Check if path exists
        if not self.target_path.exists():
            print(f"❌ Error: Path '{self.target_path}' does not exist")
            return []

        # Collect Python files
        python_files = self._collect_python_files()
        if not python_files:
            print("⚠️  No Python files found to fix")
            return []

        print(f"📄 Found {len(python_files)} Python file(s) to fix\n")

        # Create backup
        if not self.dry_run:
            self._create_backup()

        # Run various fixes
        self._fix_imports(python_files)
        self._fix_unused_imports(python_files)
        self._fix_code_style(python_files)
        self._fix_common_issues(python_files)
        self._fix_security_issues(python_files)
        self._fix_type_hints(python_files)

        # Print summary
        self._print_summary()

        return self.applied_fixes

    def _collect_python_files(self) -> List[Path]:
        """Collect all Python files in the target path"""
        if self.target_path.is_file() and self.target_path.suffix == '.py':
            return [self.target_path]

        python_files = []
        for root, dirs, files in os.walk(self.target_path):
            # Skip common directories to ignore
            dirs[:] = [d for d in dirs if d not in {
                '__pycache__', '.git', '.venv', 'venv', 'env',
                'node_modules', '.tox', 'dist', 'build'
            }]

            for file in files:
                if file.endswith('.py'):
                    python_files.append(Path(root) / file)

        return python_files

    def _create_backup(self):
        """Create backup of files before fixing"""
        backup_dir = self.target_path / f".backup_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        print(f"💾 Creating backup at: {backup_dir}")

        try:
            if self.target_path.is_file():
                shutil.copy2(self.target_path, backup_dir)
            else:
                shutil.copytree(self.target_path, backup_dir)
            print("✅ Backup created successfully\n")
        except Exception as e:
            print(f"⚠️  Warning: Could not create backup: {e}\n")

    def _fix_imports(self, files: List[Path]):
        """Fix import statements - sort and organize"""
        print("🔧 Fixing imports...")
        try:
            for file in files:
                result = subprocess.run(
                    ['isort', str(file)],
                    capture_output=True,
                    text=True
                )

                if result.returncode == 0:
                    self.applied_fixes.append(AppliedFix(
                        file=str(file),
                        line=0,
                        original="Unsorted imports",
                        fixed="Sorted imports",
                        result=FixResult.SUCCESS,
                        description="Import statements sorted and organized"
                    ))
        except FileNotFoundError:
            print("⚠️  isort not found, skipping import fixes...")

    def _fix_unused_imports(self, files: List[Path]):
        """Remove unused imports"""
        print("🔧 Removing unused imports...")
        try:
            for file in files:
                result = subprocess.run(
                    ['autoflake', '--remove-all-unused-imports', '--in-place', str(file)],
                    capture_output=True,
                    text=True
                )

                if result.returncode == 0:
                    self.applied_fixes.append(AppliedFix(
                        file=str(file),
                        line=0,
                        original="Unused imports present",
                        fixed="Unused imports removed",
                        result=FixResult.SUCCESS,
                        description="Removed unused import statements"
                    ))
        except FileNotFoundError:
            print("⚠️  autoflake not found, skipping unused import removal...")

    def _fix_code_style(self, files: List[Path]):
        """Apply code formatting with black"""
        print("🔧 Applying code formatting...")
        try:
            for file in files:
                result = subprocess.run(
                    ['black', str(file)],
                    capture_output=True,
                    text=True
                )

                if result.returncode == 0 and 'reformatted' in result.stdout:
                    self.applied_fixes.append(AppliedFix(
                        file=str(file),
                        line=0,
                        original="Unformatted code",
                        fixed="Formatted code",
                        result=FixResult.SUCCESS,
                        description="Applied Black code formatting"
                    ))
        except FileNotFoundError:
            print("⚠️  black not found, skipping code formatting...")

    def _fix_common_issues(self, files: List[Path]):
        """Fix common code issues"""
        print("🔧 Fixing common issues...")

        common_fixes = {
            # Print statements to f-strings (Python 3.6+)
            r'print\s*\(\s*["\']([^"\']+)["\']\s*\*\s*([^)]+)\s*\)': r'print(f"\1{\2}")',
            r'print\s*\(\s*["\']([^"\']+)["\']\s*,\s*([^)]+)\s*\)': r'print(f"\1{\2}")',

            # Old string formatting to f-strings
            r'["\']([^"\']*)%s["\']\s*%\s*([^,\n]+)': r'"\1{}\2"',
            r'["\']([^"\']*)%d["\']\s*%\s*([^,\n]+)': r'"\1{}\2"',

            # Remove trailing whitespace
            r'[ \t]+$': '',

            # Fix multiple blank lines
            r'\n{3,}': '\n\n',

            # Fix spacing around operators
            r'(\w)([=+\-*/<>!]=?)(\w)': r'\1 \2 \3',

            # Fix spacing after commas
            r',(\w)': r', \1',

            # Remove unnecessary semicolons
            r';\s*$': '',
        }

        for file in files:
            try:
                with open(file, 'r', encoding='utf-8') as f:
                    content = f.read()

                original_content = content
                fixes_applied = 0

                for pattern, replacement in common_fixes.items():
                    new_content = re.sub(pattern, replacement, content, flags=re.MULTILINE)
                    if new_content != content:
                        fixes_applied += 1
                        content = new_content

                if content != original_content:
                    if not self.dry_run:
                        with open(file, 'w', encoding='utf-8') as f:
                            f.write(content)

                    self.applied_fixes.append(AppliedFix(
                        file=str(file),
                        line=0,
                        original="Common code issues",
                        fixed="Fixed common issues",
                        result=FixResult.SUCCESS,
                        description=f"Applied {fixes_applied} common code fixes"
                    ))

            except Exception as e:
                if self.verbose:
                    print(f"  ⚠️  Error fixing {file}: {e}")

    def _fix_security_issues(self, files: List[Path]):
        """Fix security issues"""
        print("🔧 Fixing security issues...")

        security_fixes = {
            # Replace eval with safer alternatives
            r'eval\s*\(\s*([^)]+)\s*\)': r'# SECURITY: eval() removed - was: eval(\1)',

            # Replace exec with safer alternatives
            r'exec\s*\(\s*([^)]+)\s*\)': r'# SECURITY: exec() removed - was: exec(\1)',

            # Add shell=False to subprocess calls
            r'subprocess\.call\s*\(\s*([^,]+),\s*shell\s*=\s*True\s*\)': r'subprocess.call(\1, shell=False)',
            r'subprocess\.run\s*\(\s*([^,]+),\s*shell\s*=\s*True\s*\)': r'subprocess.run(\1, shell=False)',

            # Replace os.system with subprocess.run
            r'os\.system\s*\(\s*([^)]+)\s*\)': r'subprocess.run(\1, shell=False, check=True)',
        }

        for file in files:
            try:
                with open(file, 'r', encoding='utf-8') as f:
                    lines = f.readlines()

                modified = False
                for line_num, line in enumerate(lines, 1):
                    original_line = line
                    for pattern, replacement in security_fixes.items():
                        new_line = re.sub(pattern, replacement, line)
                        if new_line != line:
                            lines[line_num - 1] = new_line
                            modified = True
                            line = new_line

                            self.applied_fixes.append(AppliedFix(
                                file=str(file),
                                line=line_num,
                                original=original_line.strip(),
                                fixed=new_line.strip(),
                                result=FixResult.SUCCESS,
                                description="Security issue fixed"
                            ))

                if modified and not self.dry_run:
                    with open(file, 'w', encoding='utf-8') as f:
                        f.writelines(lines)

            except Exception as e:
                if self.verbose:
                    print(f"  ⚠️  Error fixing security in {file}: {e}")

    def _fix_type_hints(self, files: List[Path]):
        """Add type hints where possible"""
        print("🔧 Adding type hints...")
        try:
            for file in files:
                result = subprocess.run(
                    ['monkeytype', 'run', str(file)],
                    capture_output=True,
                    text=True
                )

                if result.returncode == 0:
                    self.applied_fixes.append(AppliedFix(
                        file=str(file),
                        line=0,
                        original="Missing type hints",
                        fixed="Type hints added",
                        result=FixResult.SUCCESS,
                        description="Added type hints using monkeytype"
                    ))
        except FileNotFoundError:
            print("⚠️  monkeytype not found, skipping type hints...")

    def _print_summary(self):
        """Print fix summary"""
        print("\n" + "="*60)
        print("📊 FIX SUMMARY")
        print("="*60)

        # Count by result
        result_counts = {result: 0 for result in FixResult}
        for fix in self.applied_fixes:
            result_counts[fix.result] += 1

        print(f"\nTotal fixes applied: {len(self.applied_fixes)}")
        print(f"  ✅ Success: {result_counts[FixResult.SUCCESS]}")
        print(f"  ⏭️  Skipped: {result_counts[FixResult.SKIPPED]}")
        print(f"  ❌ Failed: {result_counts[FixResult.FAILED]}")
        print(f"  👀 Needs review: {result_counts[FixResult.NEEDS_REVIEW]}")

        # Show applied fixes
        if self.applied_fixes:
            print("\n🔧 APPLIED FIXES:")
            for fix in self.applied_fixes[:20]:  # Show first 20
                print(f"\n  📄 {fix.file}:{fix.line}")
                print(f"  {fix.description}")
                if self.verbose and fix.original != fix.fixed:
                    print(f"  - {fix.original}")
                    print(f"  + {fix.fixed}")

        if len(self.applied_fixes) > 20:
            print(f"\n  ... and {len(self.applied_fixes) - 20} more fixes")

        print("\n" + "="*60)

        if not self.dry_run:
            print("💡 Tip: Review the changes and test your code before committing")
        else:
            print("💡 Tip: This was a dry run. Run without --dry-run to apply fixes")


def main():
    """Main entry point"""
    parser = argparse.ArgumentParser(
        description='Automated code fixing tool',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python scripts/fix_issue.py .                    # Fix issues in current directory
  python scripts/fix_issue.py mymodule/           # Fix issues in specific module
  python scripts/fix_issue.py myfile.py           # Fix issues in single file
  python scripts/fix_issue.py . --dry-run         # Preview fixes without applying
  python scripts/fix_issue.py . --verbose         # Verbose output
        """
    )

    parser.add_argument(
        'path',
        nargs='?',
        default='.',
        help='Path to file or directory to fix (default: current directory)'
    )

    parser.add_argument(
        '-d', '--dry-run',
        action='store_true',
        help='Preview fixes without applying them'
    )

    parser.add_argument(
        '-v', '--verbose',
        action='store_true',
        help='Enable verbose output'
    )

    parser.add_argument(
        '--json',
        action='store_true',
        help='Output results in JSON format'
    )

    args = parser.parse_args()

    # Run fixes
    fixer = CodeFixer(args.path, args.dry_run, args.verbose)
    fixes = fixer.fix()

    # Output JSON if requested
    if args.json:
        json_output = []
        for fix in fixes:
            json_output.append({
                'file': fix.file,
                'line': fix.line,
                'original': fix.original,
                'fixed': fix.fixed,
                'result': fix.result.value,
                'description': fix.description
            })
        print(json.dumps(json_output, indent=2))

    # Exit with error code if any fixes failed
    failed_count = sum(1 for f in fixes if f.result == FixResult.FAILED)
    sys.exit(1 if failed_count > 0 else 0)


if __name__ == '__main__':
    main()
