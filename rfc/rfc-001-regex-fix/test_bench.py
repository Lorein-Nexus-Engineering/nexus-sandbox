# filepath: nexus-sandbox/rfc/rfc-001-regex-fix/test_bench.py
import re
import pytest

def test_regex_variable_extraction():
    """Simulate the brittle extraction mechanism under standard conditions."""
    pattern = r"\{\{([^}]+)\}\}"
    prompt_template = "Hello {{USER_NAME}}, welcome to {{SYSTEM_NAME}}."
    
    extracted = re.findall(pattern, prompt_template)
    
    # Assert successful extraction under happy path
    assert extracted == ["USER_NAME", "SYSTEM_NAME"]

def test_regex_malformed_fail():
    """Demonstrate the vulnerability causing the technical debt (DEBT-001)."""
    pattern = r"\{\{([^}]+)\}\}"
    malformed_template = "Hello {{USER_NAME , missing closure brace."
    
    extracted = re.findall(pattern, malformed_template)
    
    # The regex fails to capture the token due to syntax error
    assert "USER_NAME" not in extracted
