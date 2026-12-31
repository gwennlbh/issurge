# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Fixed

- Show the installed version instead of `vNone` in `issurge --help`.

## [1.9.0] - 2026-11-02

### Added 

- Syntax help directly in the CLI

## [1.8.0] - 2026-07-10

### Added

- Shorthand issue fields syntax: use `:option` instead of `:field=option` when the option is unambiguous

## [1.7.0] - 2026-07-09

### Changed

- Make issue fields & options case-insensitive in the `:field=value` syntax

## [1.6.0] - 2026-06-08

### Changed

- Show issue fields in lists of issues on terminal

## [1.5.2] - 2026-06-08

### Fixed

- Fix Github API usage for setting issue field values

## [1.5.1] - 2026-06-08

### Fixed

- Dry-running would not longer be useful due to Github repo info retrievial being dry-runned

## [1.5.0] - 2026-06-08

### Added

- Support for issue fields with `:FIELD=VALUE` in title

### Fixed

- Mojibake on Windows due to the file not being read as UTF-8

## [1.4.0] - 2026-02-11

### Added

- Set blocked-by (issue dependencies) with `>n` or `>.n` syntax (use `.n` to set the dependency thru a reference). Also works in the description, the `>` gets replaced with a `#`

## [1.3.2] - 2026-02-09

### Changed

- Parent issue can be set from within the description. The `^` will be replaced with a `#`.

### Fixed

- Parent issues would be added by adding the child issue's number instead of id (which resulted in a 404 from github's API)

## [1.3.1] - 2026-02-09

### Fixed

- Parent was not inherited by child issues when using the `^` syntax to set the parent.

  This is now the case, if a parent fragment sets the parent and a issue does not, it will inherit the parent issue from its parent fragment. If a issue sets its parent with the `^` syntax, it will override the parent fragment.

  For example:

  ```issurge
  ^3
    This one has parent #3
    This one also has parent #3
    ^5 This one has parent #5 instead of #3
  ```

## [1.3.0] - 2026-02-09

### Added

- Word `^n` or `^.n` to set parent of the issue we're creating to `n` (use `.n` to set the parent thru a reference)

### Changed

- Dropped Python 3.11 support

## [1.2.1] - 2025-10-13

### Changed

- Added Python 3.14 support
- Dropped Python 3.10 support

## [1.2.0] - 2025-05-23

### Fixed

- A leftover "not stubbed :(" debug log was printed
- One-shot mode message used a weird "Created issue #(number, url)" format

### Changed

- "Created issue" messages now include the URL to the issue

## [1.1.0] - 2025-05-02

### Added

- On github repositories in organizations, using `~issuetype` will now set the issue's type instead of adding a label, if `issuetype` case-insensitively matches one of the issue's organization's issue types. Setting multiple issue types results in an error.

## [1.0.1] - 2025-05-02

### Fixed

- Fixed an issue where a issue reference was not replaced when followed by a non-space punctuation character (e.g. `see #.1, #.2` would not replace `#.1`) (#15)

## [1.0.0] - 2025-05-01

### Added

- `--open` to open created issue(s) in the browser

## [0.6.4] - 2025-04-30

### Changed

- Nothing, just a CI fail on the previous release 🥺

## [0.6.3] - 2025-04-30

### Changed

- Upgraded dependencies

## [0.6.2] - 2025-04-30

### Changed

- Support Python ≥ 3.12 again (by migrating away from [ward](https://github.com/darrenburns/ward) to pytest)

## [0.6.1] - 2025-02-19

### Fixed

- Previous release seemingly contained no changes?
- Prevent strict reference resolving in dry-run mode

## [0.6.0] - 2025-02-19

### Added

- Add support for referecing not-yet-created issues! see [#13](https://github.com/gwennlbh/issurge/issues/13)

## [0.5.0] - 2024-07-13

### Added

- support for ssh remotes

## [0.4.1] - 2024-01-02

### Added

- a setup.py script for AUR deployment

## [0.4.0] - 2023-04-02

### Added

- one-shot mode (see #1)

## [0.3.0] - 2023-04-02

### Changed

- words that start with a sigil (labels, milestones, assignees) and are in the middle of a title are now added to the title, without the sigil (see README.md for more explanations)

### Fixed

- crashes

## [0.2.0] - 2023-04-02

### Added

- Github support (requires gh to be installed)
- Initial release.

## [0.1.0]

[Unreleased]: https://github.com/gwennlbh/issurge/compare/v1.9.0...HEAD
[1.9.0]: https://github.com/gwennlbh/issurge/compare/v1.8.0...v1.9.0
[1.8.0]: https://github.com/gwennlbh/issurge/compare/v1.7.0...v1.8.0
[1.7.0]: https://github.com/gwennlbh/issurge/compare/v1.6.0...v1.7.0
[1.6.0]: https://github.com/gwennlbh/issurge/compare/v1.5.2...v1.6.0
[1.5.2]: https://github.com/gwennlbh/issurge/compare/v1.5.1...v1.5.2
[1.5.1]: https://github.com/gwennlbh/issurge/compare/v1.5.0...v1.5.1
[1.5.0]: https://github.com/gwennlbh/issurge/compare/v1.4.0...v1.5.0
[1.4.0]: https://github.com/gwennlbh/issurge/compare/v1.3.2...v1.4.0
[1.3.2]: https://github.com/gwennlbh/issurge/compare/v1.3.1...v1.3.2
[1.3.1]: https://github.com/gwennlbh/issurge/compare/v1.3.0...v1.3.1
[1.3.0]: https://github.com/gwennlbh/issurge/compare/v1.2.1...v1.3.0
[1.2.1]: https://github.com/gwennlbh/issurge/compare/v1.2.0...v1.2.1
[1.2.0]: https://github.com/gwennlbh/issurge/compare/v1.1.0...v1.2.0
[1.1.0]: https://github.com/gwennlbh/issurge/compare/v1.0.1...v1.1.0
[1.0.1]: https://github.com/gwennlbh/issurge/compare/v1.0.0...v1.0.1
[1.0.0]: https://github.com/gwennlbh/issurge/compare/v0.6.2...v1.0.0
[0.6.3]: https://github.com/gwennlbh/issurge/compare/v0.6.2...v0.6.3
[0.6.2]: https://github.com/gwennlbh/issurge/compare/v0.6.1...v0.6.2
[0.6.1]: https://github.com/gwennlbh/issurge/compare/v0.6.0...v0.6.1
[0.6.0]: https://github.com/gwennlbh/issurge/compare/v0.5.0...v0.5.0
[0.5.0]: https://github.com/gwennlbh/issurge/compare/v0.4.1...v0.5.0
[0.4.1]: https://github.com/gwennlbh/issurge/compare/v0.4.0...v0.4.1
[0.4.0]: https://github.com/gwennlbh/issurge/compare/v0.3.0...v0.4.0
[0.3.0]: https://github.com/gwennlbh/issurge/compare/v0.2.0...v0.3.0
[0.2.0]: https://github.com/gwennlbh/issurge/compare/v0.1.0...v0.2.0
[0.1.0]: https://github.com/gwennlbh/issurge/releases/tag/v0.1.0
