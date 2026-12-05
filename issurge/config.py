import subprocess
from functools import cache
from pathlib import Path
from typing import NamedTuple

import yaml
from platformdirs import PlatformDirs


class ConfigDisplay(NamedTuple):
    """
    Available format fields:
    {number}, {title}, {type}, {fields.<field name>}, {milestone}, {labels}

    Custom formatters:
    {labels}: colorized by color label, space-separated, prefixed by ~
    {type}: like labels, by color is on the background not text
    {fields.*}, number datatype: allows {:€/£/$/¥} for money, {:%} for percentage, {:hours}, {:minutes}, {:seconds}
    {fields.*}, single select: colorized by option color, prefixed by :
    {fields.*}, others: nothing special
    """

    issue_list_item: str | tuple[str, str]


class Config(NamedTuple):
    display: ConfigDisplay


@cache
def config() -> Config:
    if config_path().exists():
        parsed = yaml.safe_load(config_path().read_text("utf8"))
        return Config(display=ConfigDisplay(**parsed["display"]))

    config_path().parent.mkdir(parents=True, exist_ok=True)
    config_path().write_text(
        yaml.safe_dump(
            DEFAULT_CONFIG._asdict() | {"display": DEFAULT_CONFIG.display._asdict()}
        )
    )
    return DEFAULT_CONFIG


def config_path() -> Path:
    # check for local config override
    # TODO: merge configs instead of just overriding with local
    # climb to git root

    git_root = None
    try:
        ran = subprocess.run(
            ["git", "rev-parse", "--show-toplevel"], check=True, capture_output=True
        )

        git_root = Path(ran.stdout.decode("utf8"))

    except subprocess.CalledProcessError:
        pass

    local_path = (git_root or Path(".")) / ".issurge.yaml"

    if local_path.exists():
        return local_path

    dirs = PlatformDirs("issurge", "gwennlbh")
    return dirs.user_config_path / "config.yml"


DEFAULT_CONFIG = Config(display=ConfigDisplay(issue_list_item="- #{number}: {title}"))
