# CodeSearch

CodeSearch is a small command line tool I use to search through local folders of code and snippets.
It is intentionally simple and focused on my own workflow rather than being a generic full text search engine.

The idea is:
- point it at one or more folders
- let it build a lightweight index of file paths and line level matches
- run quick searches from the terminal when I cannot remember where I wrote something

This is not meant to replace mature tools.
It is just a personal side project that I can tweak whenever I feel like it.

## Goals

- Make it easy to scan search results from the terminal.
- Keep the codebase readable and small.
- Avoid external services or databases.

## Non-goals

- Fancy UI.
- Perfect ranking.
- Handling extremely large repositories.

## Usage

The basic call looks like this:

```bash
codesearch \"keyword\" path/to/project
```

If you do not want to type folders every time, you can create a small config file at `~/.codesearch.json`:

```json
{
  \"roots\": [\"~/code\", \"~/notes\"],
  \"extensions\": [\"py\", \"md\"]
}
```

When no paths are provided on the command line, the tool will fall back to whatever you configured there.
