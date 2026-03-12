from backend.app.services.extract import extract_action_items


def test_extract_action_items():
    text = """
    This is a note
    - TODO: write tests
    - ACTION: review PR
    - Ship it!
    Not actionable
    """.strip()
    items = extract_action_items(text)
    assert "TODO: write tests" in items
    assert "ACTION: review PR" in items
    assert "Ship it!" in items


def test_extract_due_date():
    text = """
    - Fix login bug Due: 2024-03-15
    - Update docs Due:2025-12-01
    - Nothing special here
    """.strip()
    items = extract_action_items(text)
    assert "Fix login bug Due: 2024-03-15" in items
    assert "Update docs Due:2025-12-01" in items
    assert "Nothing special here" not in items


def test_extract_due_date_case_insensitive():
    text = """
    - Refactor module due: 2026-06-30
    - Deploy service DUE: 2026-07-01
    """.strip()
    items = extract_action_items(text)
    assert "Refactor module due: 2026-06-30" in items
    assert "Deploy service DUE: 2026-07-01" in items


def test_extract_urgent_keyword():
    text = """
    - URGENT: call the client
    - This task is urgent to complete
    - Regular task here
    """.strip()
    items = extract_action_items(text)
    assert "URGENT: call the client" in items
    assert "This task is urgent to complete" in items
    assert "Regular task here" not in items


def test_extract_urgent_keyword_case_insensitive():
    text = """
    - Urgent: fix the broken pipeline
    - URGENT rollback needed
    - Just a normal note
    """.strip()
    items = extract_action_items(text)
    assert "Urgent: fix the broken pipeline" in items
    assert "URGENT rollback needed" in items
    assert "Just a normal note" not in items


def test_extract_various_bullet_styles():
    text = """
    * TODO: finish report
    • ACTION: send email
    > TODO: check dashboard
    1. URGENT: deploy hotfix
    2) Ship it!
    - Regular non-action line
    """.strip()
    items = extract_action_items(text)
    assert "TODO: finish report" in items
    assert "ACTION: send email" in items
    assert "TODO: check dashboard" in items
    assert "URGENT: deploy hotfix" in items
    assert "Ship it!" in items
    assert "Regular non-action line" not in items


def test_extract_numbered_bullets():
    text = """
    1. TODO: write migration script
    2. ACTION: notify the team
    3. Just a numbered note
    10. URGENT: patch the server
    """.strip()
    items = extract_action_items(text)
    assert "TODO: write migration script" in items
    assert "ACTION: notify the team" in items
    assert "Just a numbered note" not in items
    assert "URGENT: patch the server" in items


def test_extract_extra_whitespace():
    text = "   *   TODO: clean up code"
    items = extract_action_items(text)
    assert "TODO: clean up code" in items


def test_extract_extra_whitespace_multiline():
    text = """
       -    ACTION: run linter
       *    URGENT: fix memory leak
       >    Ship the release!
    """.strip()
    items = extract_action_items(text)
    assert "ACTION: run linter" in items
    assert "URGENT: fix memory leak" in items
    assert "Ship the release!" in items


def test_extract_no_false_positives():
    text = """
    This is a normal sentence.
    Just some description text.
    No action needed here.
    A line mentioning due dates in text but no pattern.
    """.strip()
    items = extract_action_items(text)
    assert items == []


def test_extract_empty_and_blank_lines():
    text = "\n\n   \n\n"
    items = extract_action_items(text)
    assert items == []


def test_extract_todo_case_insensitive():
    text = """
    - todo: lowercase todo
    - Todo: mixed case
    - ACTION: uppercase action
    - action: lowercase action
    """.strip()
    items = extract_action_items(text)
    assert "todo: lowercase todo" in items
    assert "Todo: mixed case" in items
    assert "ACTION: uppercase action" in items
    assert "action: lowercase action" in items
