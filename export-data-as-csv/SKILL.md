---
name: export-data-as-csv
description: Use when input contains data structures — projects, teams, budgets, metrics, KPIs, or similar fields and values — that need exporting as properly formatted CSV, e.g. to open in a spreadsheet or load elsewhere. Triggers: "export this as CSV", "turn this into a spreadsheet", "pull the data out as CSV".
---

# Export Data as CSV

Find all mentions of data structures within an input and output properly
formatted CSV data that perfectly represents what's in the input. The
output is one CSV table: columns named after the fields found in the
input, one row per set of field data — nothing else.

## Rules

- Use the fields found in the input, don't make up your own.

## Steps

1. Read the whole input and understand the context of everything.
2. Find all mention of data structures, e.g., projects, teams, budgets,
   metrics, KPIs, etc., and think about the name of those fields and the
   data in each field.

## Output

A CSV file that contains all the data structures found in the input, in
this shape:

```
{field 1 name},{field 2 name},{field 3 name}
{data},{data},{data}
```

Adapted from the Fabric pattern `export_data_as_csv`.
