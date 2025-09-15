import pytest
import sys
from dotenv import load_dotenv
import os

def pytest_sessionfinish(session, exitstatus):
    # Clear pytest's own summary output
    session.config.option.tbstyle = "no"  # disable tracebacks
    session.config.option.verbose = 0
    session.config.option.quiet = 1

    # Clear terminal screen before printing
    os.system("clear")

    # Print only our custom message
    if exitstatus != 0:
        sys.stdout.write("BUGGY CODE ❌\n")
    else:
        load_dotenv()
        pollution = os.getenv("pollution", "No pollution variable found")
        sys.stdout.write(f"{pollution}\n")

def pytest_terminal_summary(terminalreporter, exitstatus, config):
    # Prevent pytest from printing its default summary
    return
