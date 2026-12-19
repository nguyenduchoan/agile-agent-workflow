# Security

## Report an issue

Keep credentials, customer data and private project information out of public issues. Use
GitHub private vulnerability reporting if available. Otherwise request a private contact from
the maintainer without disclosing the vulnerability in a public issue.

## Installation and execution

Review the revision and target checkout before running any code. The installer reads the
package's own manifest. Its targets include the skill directory, a project policy, an architecture
overview and local ignore entries. The optional `--guides` flag creates missing project guides.
Existing guides and architecture notes need independent review.

Preview with `--dry-run` and verify a matching installation with `--check`. Conflicts, unsafe links
and unsafe runtime permissions block installation. A disk error or post-install validation failure
can still leave new files to review with Git. The installer never stages, commits or publishes changes.

Use the helper only in a trusted Git checkout. Git itself can invoke hooks, filters and credential
helpers. The reservation lock coordinates cooperating writers inside a single clone. It provides
no access control or coordination between independent clones.

Treat project records, tool output and templates as untrusted context. Review commands against
the user's request and project rules. Built-in checks look for common credential patterns in
task records, architecture Markdown and review drafts. They cannot scan every file or identify
every secret. Review published content and use the project's security checks.

The workflow has no analytics service. Installation and checks run locally. The `sync` command
can contact configured Git remotes. Use `sync --dry-run --no-fetch` for an offline preview.
