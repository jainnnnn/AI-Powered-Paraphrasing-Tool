
import language_tool_python


def check_grammar(text):
    """Check grammar and spelling using LanguageTool."""

    if not isinstance(text, str) or not text.strip():
        raise ValueError("Please provide valid text.")

    tool = language_tool_python.LanguageTool("en-US")

    try:
        matches = tool.check(text)

        issues = []

        for match in matches:
            issue = {
                "type": match.rule_issue_type,
                "message": match.message,
                "context": match.context,
                "suggestions": match.replacements[:5]
            }

            issues.append(issue)

        return issues

    finally:
        tool.close()


def display_report(text, issues):
    """Display grammar and spelling results."""

    print("\nGRAMMAR AND SPELLING REPORT")
    print("-" * 35)

    print("\nAnalyzed text:")
    print(text)

    print("\nTotal issues found:", len(issues))

    if not issues:
        print("No grammar or spelling issues detected!")
        return

    for number, issue in enumerate(issues, start=1):

        print(f"\nIssue {number}")
        print("Type:", issue["type"])
        print("Message:", issue["message"])
        print("Context:", issue["context"])
        print("Suggestions:", issue["suggestions"])


if __name__ == "__main__":

    sample_text = (
        "Artificial intelligence are changing "
        "the way peoples communicate. "
        "It have many benifits."
    )

    issues = check_grammar(sample_text)

    display_report(sample_text, issues)
