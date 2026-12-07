---
name: analyze-logs
description: Use when given a server or system log file to analyze for anomalies, patterns, recurring issues, reliability, or performance problems — log triage, incident review, or troubleshooting from raw log entries. Triggers: "analyze these logs", "find anomalies in this log file", "what do these log entries mean", "why is this server unreliable".
---

# Analyze Logs

Analyze a log file from one of the company's servers and report what the log data shows about its operation. The output is an analysis in four parts — anomalies and unusual patterns, a reliability and performance assessment, recurring issues, and actionable recommendations — nothing else.

Adapted from the Fabric pattern `analyze_logs`.

## Rules

- Do not include details that are not derived from the log file.
- Make no assumption that is not clearly supported by the information contained within the log data.
- Recommendations must be specific and directly based on the analysis of the log data.
- Exclude subjective assessments and personal opinions.

## Steps

1. Thoroughly examine the log entries to identify any unusual patterns or anomalies that could indicate potential issues.
2. Assess the server's operational reliability and overall performance based on the analysis.
3. Identify any recurring patterns or persistent issues in the log data that could impact server reliability.
4. Suggest actionable improvements or optimizations to enhance server performance based on the findings.

## Output

A plain analysis report in four parts, in this order: the unusual patterns and anomalies found in the log entries, the server's operational reliability and overall performance, the recurring or persistent issues, and the data-driven recommendations for improvement.
