import re
import json
from typing import List, Dict
from backend.sandbox.executor import SandboxExecutor

class TestRunnerAgent:
    def __init__(self, sandbox: SandboxExecutor):
        self.sandbox = sandbox

    def run_tests(self, repo_path: str) -> Dict[str, List[Dict]]:
        """Runs linting and tests, returning categorized errors."""
        errors = []

        # 1. Smart Dependency Installation
        print("Checking dependencies...")
        # Check for requirements.txt
        check_reqs = self.sandbox.run_command(repo_path, "ls requirements.txt")
        if "No such file" not in check_reqs and "cannot access" not in check_reqs:
            print("Installing from requirements.txt...")
            self.sandbox.run_command(repo_path, "pip install -r requirements.txt")
        
        # Always install testing tools
        self.sandbox.run_command(repo_path, "pip install pytest pytest-json-report flake8 mypy")

        # 2. Run Flake8 (Linting)
        print("Running Flake8...")
        flake8_output = self.sandbox.run_command(repo_path, "flake8 . --format=default")
        errors.extend(self._parse_flake8(flake8_output))

        # 3. Run Pytest (Logic/Syntax) with JSON Report
        print("Running Pytest...")
        # We ignore the exit code because we expect failures
        self.sandbox.run_command(repo_path, "pytest --json-report --json-report-file=report.json")
        
        # Read the JSON report
        report_json_str = self.sandbox.run_command(repo_path, "cat report.json")
        errors.extend(self._parse_pytest_json(report_json_str))

        return {"errors": errors}

    def _parse_flake8(self, output: str) -> List[Dict]:
        errors = []
        # Pattern: path/to/file.py:15:1: E302 expected 2 blank lines
        pattern = re.compile(r"([^:\n]+):(\d+):\d+: ([A-Z]\d+) (.*)")
        for line in output.splitlines():
            match = pattern.search(line)
            if match:
                errors.append({
                    "file": match.group(1).strip(),
                    "line": int(match.group(2)),
                    "type": "LINTING",
                    "message": f"{match.group(3)} {match.group(4)}"
                })
        return errors

    def _parse_pytest_json(self, json_str: str) -> List[Dict]:
        errors = []
        try:
            # The sandbox output might contain other noise, try to find the JSON object
            # This is a bit simplistic, assuming cat output is clean or dominated by JSON
            # In a real shell, 'cat' might be mixed with logs if not careful. 
            # Ideally, we'd copy the file out, but reading stdout is faster for here.
            
            # Find start and end of JSON
            json_start = json_str.find('{')
            json_end = json_str.rfind('}') + 1
            if json_start == -1 or json_end == 0:
                print("Could not find JSON in report output")
                return []
                
            clean_json = json_str[json_start:json_end]
            report = json.loads(clean_json)
            
            # Syntax Errors often appearing in the "tests" or "collectors" section
            for collector in report.get("collectors", []):
                if collector.get("outcome") == "failed":
                    # This is usually a SyntaxError or Import Error at module level
                    longrepr = collector.get("longrepr", "")
                    # Extract file/line from longrepr usually looks like:
                    # "file /app/src/utils.py, line 15"
                    # Or we can rely on result.nodeid which is "src/utils.py"
                    
                    file_path = collector.get("nodeid", "").split("::")[0]
                    
                    # Try to parse line number from the crash entry if available
                    crash = collector.get("crash", {})
                    line_no = crash.get("lineno", 0)
                    message = crash.get("message", "Collection failed")

                    bug_type = "SYNTAX" if "SyntaxError" in message else "IMPORT"
                    
                    errors.append({
                        "file": file_path,
                        "line": line_no,
                        "type": bug_type,
                        "message": message
                    })

            # Test Failures
            for test in report.get("tests", []):
                if test.get("outcome") == "failed":
                    # Look at call > crash
                    crash = test.get("call", {}).get("crash", {})
                    if not crash:
                         # Sometimes setup fails
                         crash = test.get("setup", {}).get("crash", {})

                    file_path = crash.get("path", test.get("nodeid", "").split("::")[0])
                    line_no = crash.get("lineno", 0)
                    message = crash.get("message", "Test failed")
                    
                    errors.append({
                        "file": file_path,
                        "line": line_no,
                        "type": "LOGIC",
                        "message": message
                    })

        except json.JSONDecodeError:
            print("Failed to decode pytest JSON report")
        except Exception as e:
            print(f"Error parsing pytest report: {e}")
            
        return errors
