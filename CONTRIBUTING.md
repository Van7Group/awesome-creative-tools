# Contributing to Awesome Creative Tools

Creative tools for design, illustration, typography, animation, video editing and audio production.

## Suggest a resource

Use the official HTTPS page or repository. Check that the link reaches the project, search the full directory for duplicates and explain how the resource fits the section.

The [VAN7 Storage catalog](https://github.com/Van7Group/van7-storage) assigns IDs. Submit new entries and corrections there first. Keep the original ID and its type when updating this directory's snapshot in `tools.json`. The source revision identifies the upstream data. The README is a selection from the directory.

## Edit the list

Use one line per entry and sort names alphabetically within each section.

```markdown
- [Project](https://example.org/) — short description of what the project does.
```

Use a lowercase description, preserve proper names, end with a period and avoid promotional language. Keep Contents in the same order as the sections.

## Check your changes

Run these commands at the repository root with Python 3.10 or later.

```sh
python scripts/build_views.py
python scripts/build_views.py --check
python scripts/lint.py
```

Submit one topic per pull request. Contributions to this list are released under [CC0 1.0](LICENSE).
