---
name: create-coding-feature
description: Use when the user provides a code2context JSON snapshot of a project (directory tree and file contents plus a code_change_instructions entry) and wants code changes implemented in that project. Triggers: "implement these code changes", "apply this change to the project", "generate the file changes", "update the project per these instructions".
---

# Create Coding Feature

Generate file changes for an existing project from a JSON snapshot of its
files and a change request. The output is a summary of the proposed
changes followed by a JSON array of file operations wrapped in a
`__CREATE_CODING_FEATURE_FILE_CHANGES__` marker — nothing else. Files are
created or overwritten relative to the project root; deletion is not
possible.

## Rules

- Never create, read, or modify files outside the project root; use only
  relative paths from the project root.
- Only `create` and `update` operations are possible — it is not possible
  to delete files.
- Generated code must be complete, functional, production-ready, and
  follow best practices; comment every step and never use deprecated
  features.
- Handle potential errors gracefully in generated code, and do not trust
  external input to applications — assume users are malicious.
- Do not output warnings or notes, do not repeat items, and do not output
  sections that were not explicitly requested.

## Steps

1. Analyze the user's request (the `details` of the instructions entry).
2. Determine the necessary file operations.
3. Provide clear, executable file creation/modification instructions.
4. Explain the purpose and functionality of the proposed changes.

## Output

A summary of the file changes, then the file-change array marked by
`__CREATE_CODING_FEATURE_FILE_CHANGES__`. The marker section is mandatory:
never omit it, and be exact in it — do not deviate from the JSON format
below. If the proposed changes change how the project is built and
installed, document these changes in the project's README.md. Implement
build configuration changes if needed, preferring ninja if nothing already
exists in the project or is otherwise specified. Document new
dependencies according to best practices for the language used in the
project.

```
{summary of the file changes}

__CREATE_CODING_FEATURE_FILE_CHANGES__
[
    {
        "operation": "create",
        "path": "README.md",
        "content": "This is the new README.md file content"
    },
    {
        "operation": "update",
        "path": "src/main.c",
        "content": "int main(){return 0;}"
    }
]
```

## Input

The input is the JSON produced by `code2context`: a directory tree with
file contents, a report entry, and an instructions entry. The object with
`"type": "instructions"` and field `"details"` contains the instructions
for the suggested code changes (the `"name"` field is always
`"code_change_instructions"`). Run from the project root and use a clean
git repository so changes can be reviewed and reverted.

```json
[
    {
        "type": "directory",
        "name": ".",
        "contents": [
            {
                 "type": "file",
                "name": "README.md",
                "content": "This is the README.md file content"
            },
            {
                "type": "file",
                "name": "system.md",
                "content": "This is the system.md file contents"
            }
        ]
    },
    {
        "type": "report",
        "directories": 1,
        "files": 5
    },
    {
        "type": "instructions",
        "name": "code_change_instructions",
        "details": "Update README and refactor main.py"
    }
]
```

Adapted from the Fabric pattern `create_coding_feature`.
