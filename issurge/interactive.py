from . import github
from .parser import Issue
from .ui.formatters import format_issue_list_item


def create_issue(words: str) -> Issue:
    issue, expects_description = Issue.parse(words)
    if expects_description:
        print(
            "Please enter a description for the issue (submit 2 empty lines to finish):"
        )
        description = ""
        next_empty_is_finish = False
        while True:
            line = input("> ")
            if line == "":
                if next_empty_is_finish:
                    break
                next_empty_is_finish = True
            else:
                next_empty_is_finish = False

            description += line + "\n"

        issue = Issue(**(issue._asdict() | {"description": description.strip()}))

    return issue


def display_issue(number: int | None, fallback: Issue):
    issue = github.issue_by_number(number) or github.IssueFromGithub(
        id=0,
        number=0,
        title=fallback.title,
        type=None,
        milestone=fallback.milestone,
        description=fallback.description,
        labels=fallback.labels,
        fields=github.IssueFieldValues(
            {key: ("text", str(value)) for key, value in fallback.fields.items()}
        ),
    )

    print(format_issue_list_item(issue))
