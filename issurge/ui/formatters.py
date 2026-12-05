import shutil
import string
from io import StringIO
from typing import Any

import rich.text
from rich.console import Console
from rich.markdown import Markdown
from rich.style import Style
from rich.table import Table

from issurge import github
from issurge.config import config


def format_issue_list_item(issue: github.IssueFromGithub) -> str:
    match config().display.issue_list_item:
        case (str() as left, str() as right):
            display = (left, right)
        case str() as left:
            display = (left, "")

    format_part = lambda display: rich.text.Text.from_ansi(
        IssueFormatter().format(
            display,
            number=("number", str(issue.number) or "?"),
            type=("type", issue.type),
            title=issue.title,
            fields=issue.fields,
            milestone=("milestone", issue.milestone),
            labels=("labels", issue.labels),
            description=("description", issue.description),
        )
    )

    (left, right) = display

    console = Console(width=min(shutil.get_terminal_size().columns, 100))
    grid = Table.grid(expand=True)
    grid.add_column(justify="left")
    grid.add_column(justify="right")

    with console.capture() as capture:
        grid.add_row(format_part(left), format_part(right))
        console.print(grid)

    return capture.get()


class IssueFormatter(string.Formatter):
    def format_field(self, value: Any, format_spec: str) -> Any:
        console = Console(highlight=False)
        with console.capture() as capture:
            record = lambda subj: console.print(subj, end="", overflow="ellipsis")

            match value:
                case (
                    "labels"
                    | "type"
                    | "field"
                    | "number"
                    | "description"
                    | "milestone",
                    None,
                ):
                    pass
                case ("labels", set() | list() as labels):
                    labels: set[str] | list[str]
                    record(format_labels_list(set(labels), format_spec))
                case ("type", str() as typ):
                    record(format_issue_type(typ, format_spec))
                case ("field", "number", str() as name, float() as number):
                    record(format_issue_field_number((name, number), format_spec))
                case ("field", "single_select", str() as name, str() as option):
                    record(
                        format_issue_field_single_select((name, option), format_spec)
                    )
                case ("number", str() as number):
                    record(format_issue_number(number, format_spec))
                case ("description", str() as description):
                    record(Markdown(description))
                case ("milestone", str() as milestone):
                    record(format_milestone(milestone, format_spec))
                case _:
                    if format_spec.startswith("["):
                        style, other = format_spec.replace("[", "", count=1).split(
                            "]", maxsplit=1
                        )

                        record(
                            rich.text.Text(
                                super().format_field(value, other), style=style
                            )
                        )
                    else:
                        record(super().format_field(value, format_spec))

        return capture.get()


def format_milestone(title: str, format_spec: str):
    style = Style(
        color="yellow",
        italic=True,
        link=f"https://github.com/{github.repo_info().fullname}/milestone/{github.milestone_id_by_title(title)}",
    )

    return rich.text.Text(f"{'%' + title:{format_spec}}", style=style)


def format_issue_number(number, format_spec: str):
    style = Style(
        color="blue",
        bold=True,
        link=f"https://github.com/{github.repo_info().fullname}/issues/{number}",
    )

    format_spec = format_spec or f">{github.max_issue_number_digits()}"

    return rich.text.Text(f"{'#' + number:{format_spec}}", style=style)


def format_labels_list(value: set[str], format_spec: str) -> rich.text.Text:
    out = rich.text.Text()

    for i, label in enumerate(value):
        if i > 0:
            out.append(" ")

        out.append(f"{'~' + label:{format_spec}}", style=github.color_of_label(label))

    return out


def format_issue_type(value: str, format_spec: str) -> rich.text.Text:
    out = rich.text.Text()

    color = github.color_of_issue_type(value)
    out.append(
        f"{'~' + value:{format_spec}}",
        style=f"on {color}" if color else None,
    )

    return out


def format_issue_field_number(value: tuple[str, float], format_spec: str) -> str:
    [_, number] = value

    # TODO: for money, use k if > 1_000 ? (eg 3_583.12 -> 3.8k€ instead of 3 583.12 €)
    match format_spec:
        case "€":
            return f"{number:,.2f} €".replace(",", " ")
        case "$":
            return f"${number:,.2f}"
        case "£":
            return f"£{number:,.2f}"
        case "€":
            return f"{number:,.2f}¥"
        case "%":
            return f"{number * 100:d}%"
        # TODO: duration formats?

        case _:
            return f"{number:,f}"


def format_issue_field_single_select(
    value: tuple[str, str], format_spec: str
) -> rich.text.Text:
    out = rich.text.Text()
    [field, option] = value

    color = github.color_of_field_option(field, option)
    out.append(":")
    out.append(option, style=color)

    return out
