# Contributing to Agile Agent Workflow

Use a focused branch and keep examples independent of a particular company or application.
For bug reports, include the operating system, Python and Git versions, reproduction steps in
a disposable repository, expected behavior and redacted results. See [security reporting](SECURITY.md)
before sharing sensitive details.

## Source layout

- [The plugin](plugins/agile-agent-workflow) contains the two host manifests and one shared skill.
- [The skill](plugins/agile-agent-workflow/skills/agile-agent-workflow) supplies the installer, workflow
  helper, references and icons. Keep `skill-manifest.txt` sorted and complete.
- The root launcher and the older `agile-software-delivery/scripts/` commands forward to the same source.
- Keep English and Vietnamese installation instructions consistent, including the documented options.

## Local checks

Use Python 3.10 or newer, Git and a POSIX shell on Linux or macOS. Runtime code uses the Python
standard library. The tests create disposable repositories and exercise installation, shared
worktrees, conflict handling, policy enforcement and integration.

```sh
python3 tests/verify_package.py
sh -n install-agile.sh
python3 -m compileall -q plugins agile-software-delivery/scripts tests
python3 -m unittest discover -s tests -p 'test_*.py'
```

The [GitHub Actions workflow](.github/workflows/ci.yml) also checks the archive and runs the
pinned Agent Skills validator. Before proposing a change, inspect the files in a fresh project
and verify that running the installer twice preserves existing edits. Include test results,
remaining limitations and any upgrade steps in the review description.

## Distribution

Read the [local plugin preview guide](brand/README.md) to try the same build on both hosts.
Keep the plugin versions aligned with the helper and changelog. Only package the tracked plugin
tree. Public store submissions and published release tags are separate maintainer actions.
