#!/usr/bin/env python3
"""
Code Review Script - /review command

Automated code analysis tool that reviews code for:
- Code quality issues
- Security vulnerabilities
- Type checking
- Style violations
- Best practices
"""

import argparse
import ast
import json
import os
import subprocess
import sys
from dataclasses import dataclass
from enum import Enum
from pathlib import Path
from typing import List, Optional


class IssueSeverity(Enum):
    """Severity levels for code issues"""
    CRITICAL = "critical"
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"
    INFO = "info"


@dataclass
class CodeIssue:
    """Represents a code issue found during review"""
    file: str
    line: int
    column: int
    severity: IssueSeverity
    category: str
    message: str
    suggestion: Optional[str] = None


class CodeReviewer:
    """Main code reviewer class"""

    def __init__(self, target_path: str, verbose: bool = False):
        self.target_path = Path(target_path)
        self.verbose = verbose
        self.issues: List[CodeIssue] = []

    def review(self) -> List[CodeIssue]:
        """Run full code review"""
        print(f"🔍 Reviewing code in: {self.target_path}")

        # Check if path exists
        if not self.target_path.exists():
            print(f"❌ Error: Path '{self.target_path}' does not exist")
            return []

        # Collect Python files
        python_files = self._collect_python_files()
        if not python_files:
            print("⚠️  No Python files found to review")
            return []

        print(f"📄 Found {len(python_files)} Python file(s) to review\n")

        # Run various checks
        self._run_syntax_check(python_files)
        self._run_pylint(python_files)
        self._run_flake8(python_files)
        self._run_bandit(python_files)
        self._run_mypy(python_files)
        self._run_security_scan(python_files)

        # Print summary
        self._print_summary()

        return self.issues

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

    def _run_syntax_check(self, files: List[Path]):
        """Check for syntax errors"""
        print("🔧 Checking syntax...")
        for file in files:
            try:
                with open(file, 'r', encoding='utf-8') as f:
                    ast.parse(f.read())
            except SyntaxError as e:
                self.issues.append(CodeIssue(
                    file=str(file),
                    line=e.lineno or 0,
                    column=e.offset or 0,
                    severity=IssueSeverity.CRITICAL,
                    category="syntax",
                    message=f"Syntax error: {e.msg}",
                    suggestion="Fix the syntax error before proceeding"
                ))

    def _run_pylint(self, files: List[Path]):
        """Run pylint for code quality"""
        print("🔧 Running pylint...")
        try:
            for file in files:
                result = subprocess.run(
                    ['pylint', '--output-format=json', str(file)],
                    capture_output=True,
                    text=True
                )

                if result.stdout:
                    try:
                        pylint_output = json.loads(result.stdout)
                        for msg in pylint_output:
                            severity_map = {
                                'error': IssueSeverity.HIGH,
                                'warning': IssueSeverity.MEDIUM,
                                'convention': IssueSeverity.LOW,
                                'refactor': IssueSeverity.LOW,
                                'info': IssueSeverity.INFO
                            }
                            self.issues.append(CodeIssue(
                                file=msg.get('path', str(file)),
                                line=msg.get('line', 0),
                                column=msg.get('column', 0),
                                severity=severity_map.get(msg.get('type'), IssueSeverity.INFO),
                                category="pylint",
                                message=msg.get('message', ''),
                                suggestion=msg.get('message', '')
                            ))
                    except json.JSONDecodeError:
                        pass
        except FileNotFoundError:
            print("⚠️  pylint not found, skipping...")

    def _run_flake8(self, files: List[Path]):
        """Run flake8 for style checking"""
        print("🔧 Running flake8...")
        try:
            for file in files:
                result = subprocess.run(
                    ['flake8', '--format=%(path)s:%(row)d:%(col)d: %(code)s %(text)s', str(file)],
                    capture_output=True,
                    text=True
                )

                if result.stdout:
                    for line in result.stdout.strip().split('\n'):
                        if line:
                            parts = line.split(':', 3)
                            if len(parts) >= 4:
                                self.issues.append(CodeIssue(
                                    file=parts[0],
                                    line=int(parts[1]),
                                    column=int(parts[2]),
                                    severity=IssueSeverity.LOW,
                                    category="flake8",
                                    message=parts[3].strip()
                                ))
        except FileNotFoundError:
            print("⚠️  flake8 not found, skipping...")

    def _run_bandit(self, files: List[Path]):
        """Run bandit for security issues"""
        print("🔧 Running bandit security scan...")
        try:
            result = subprocess.run(
                ['bandit', '-f', 'json', '-r', str(self.target_path)],
                capture_output=True,
                text=True
            )

            if result.stdout:
                try:
                    bandit_output = json.loads(result.stdout)
                    for result_item in bandit_output.get('results', []):
                        severity_map = {
                            'HIGH': IssueSeverity.HIGH,
                            'MEDIUM': IssueSeverity.MEDIUM,
                            'LOW': IssueSeverity.LOW
                        }
                        self.issues.append(CodeIssue(
                            file=result_item.get('filename', ''),
                            line=result_item.get('line_number', 0),
                            column=0,
                            severity=severity_map.get(result_item.get('issue_severity'), IssueSeverity.LOW),
                            category="security",
                            message=result_item.get('issue_text', ''),
                            suggestion=result_item.get('issue_text', '')
                        ))
                except json.JSONDecodeError:
                    pass
        except FileNotFoundError:
            print("⚠️  bandit not found, skipping...")

    def _run_mypy(self, files: List[Path]):
        """Run mypy for type checking"""
        print("🔧 Running mypy type check...")
        try:
            result = subprocess.run(
                ['mypy', '--show-error-codes', str(self.target_path)],
                capture_output=True,
                text=True
            )

            if result.stdout:
                for line in result.stdout.strip().split('\n'):
                    if ':' in line and 'error:' in line:
                        parts = line.split(':', 3)
                        if len(parts) >= 3:
                            self.issues.append(CodeIssue(
                                file=parts[0],
                                line=int(parts[1]),
                                column=int(parts[2]) if parts[2].isdigit() else 0,
                                severity=IssueSeverity.MEDIUM,
                                category="type",
                                message=parts[3].strip() if len(parts) > 3 else "Type error"
                            ))
        except FileNotFoundError:
            print("⚠️  mypy not found, skipping...")

    def _run_security_scan(self, files: List[Path]):
        """Custom security scan for common issues"""
        print("🔧 Running custom security scan...")
        security_patterns = {
            'eval(': 'Use of eval() is dangerous',
            'exec(': 'Use of exec() is dangerous',
            'pickle.loads': 'Unsafe pickle deserialization',
            'subprocess.call': 'Consider using subprocess.run with shell=False',
            'os.system': 'Use subprocess.run instead',
            'input()': 'Consider input validation',
        }

        for file in files:
            try:
                with open(file, 'r', encoding='utf-8') as f:
                    lines = f.readlines()

                for line_num, line in enumerate(lines, 1):
                    for pattern, message in security_patterns.items():
                        if pattern in line:
                            self.issues.append(CodeIssue(
                                file=str(file),
                                line=line_num,
                                column=line.find(pattern),
                                severity=IssueSeverity.MEDIUM,
                                category="security",
                                message=message,
                                suggestion=f"Review and potentially replace {pattern}"
                            ))
            except Exception:
                pass

    def _print_summary(self):
        """Print review summary"""
        print("\n" + "="*60)
        print("📊 REVIEW SUMMARY")
        print("="*60)

        # Count by severity
        severity_counts = {severity: 0 for severity in IssueSeverity}
        for issue in self.issues:
            severity_counts[issue.severity] += 1

        print(f"\nTotal issues found: {len(self.issues)}")
        print(f"  🔴 Critical: {severity_counts[IssueSeverity.CRITICAL]}")
        print(f"  🟠 High: {severity_counts[IssueSeverity.HIGH]}")
        print(f"  🟡 Medium: {severity_counts[IssueSeverity.MEDIUM]}")
        print(f"  🟢 Low: {severity_counts[IssueSeverity.LOW]}")
        print(f"  🔵 Info: {severity_counts[IssueSeverity.INFO]}")

        # Show critical and high issues
        critical_issues = [i for i in self.issues if i.severity in [IssueSeverity.CRITICAL, IssueSeverity.HIGH]]
        if critical_issues:
            print("\n⚠️  CRITICAL & HIGH ISSUES:")
            for issue in critical_issues[:10]:  # Show first 10
                print(f"\n  {issue.file}:{issue.line}")
                print(f"  {issue.severity.value.upper()}: {issue.message}")
                if issue.suggestion:
                    print(f"  💡 Suggestion: {issue.suggestion}")

        # Show category breakdown
        print("\n📁 Issues by category:")
        categories = {}
        for issue in self.issues:
            categories[issue.category] = categories.get(issue.category, 0) + 1

        for category, count in sorted(categories.items(), key=lambda x: x[1], reverse=True):
            print(f"  {category}: {count}")

        print("\n" + "="*60)


def main():
    """Main entry point"""
    parser = argparse.ArgumentParser(
        description='Automated code review tool',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python scripts/review.py .                    # Review current directory
  python scripts/review.py mymodule/           # Review specific module
  python scripts/review.py myfile.py           # Review single file
  python scripts/review.py . --verbose         # Verbose output
        """
    )

    parser.add_argument(
        'path',
        nargs='?',
        default='.',
        help='Path to file or directory to review (default: current directory)'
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

    # Run review
    reviewer = CodeReviewer(args.path, args.verbose)
    issues = reviewer.review()

    # Output JSON if requested
    if args.json:
        json_output = []
        for issue in issues:
            json_output.append({
                'file': issue.file,
                'line': issue.line,
                'column': issue.column,
                'severity': issue.severity.value,
                'category': issue.category,
                'message': issue.message,
                'suggestion': issue.suggestion
            })
        print(json.dumps(json_output, indent=2))

    # Exit with error code if critical issues found
    critical_count = sum(1 for i in issues if i.severity == IssueSeverity.CRITICAL)
    sys.exit(1 if critical_count > 0 else 0)


if __name__ == '__main__':
    main()
