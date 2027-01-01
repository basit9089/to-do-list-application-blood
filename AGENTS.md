# Agent instructions

## Project

To-Do List Application — Blood. Source: Documents/project.txt, Project 2 (line 1); OpenBoard TDL / TDL-1.
Technology: Blood 0.0.28 (experimental).
OpenBoard project key: B002. Repository target: https://github.com/basit9089/to-do-list-application-blood.

## Structure and architecture

Read docs/REQUIREMENTS.md and docs/ARCHITECTURE.md first.
main.blood and package.blood contain the Blood scaffold.
The scripts/ directory builds the documentation preview.

## Development

Follow the conventions in the existing source. Keep changes focused on one OpenBoard task.
Commands are in BUILD-AND-TEST.md.

```text
blood check
blood test --engine vm
blood build -o build/app
```

## Workflow

Use the OpenBoard CLI to find the next task with `openboard next B002`.
Read it with `openboard show <task-id>`. Claim it with your agent name before work.
Record test results and blockers in task notes. Release unfinished work or mark accepted work done.
Use a branch for changes and preserve existing history. Avoid committing private data or credentials.

## Pages

The workflow builds a documentation preview from scripts/build_docs.py.
The target URL is https://basit9089.github.io/to-do-list-application-blood/. Deployment has not been verified.
Backend processes and databases require separate hosting.

## Completion

Meet the task acceptance criteria, run the relevant tests, and record the results in OpenBoard.
Report missing tools or integrations as blockers. Do not mark unverified work complete.
