# IncidentChronicle

**Incident response · Python 3.10+ · Standard library only**

Normalize, sort and export a reproducible UTC incident timeline.

## Quick start

From this project directory:

```bash
python tool.py examples/events.csv --format markdown
```

Use synthetic or authorized case evidence; preserve original evidence independently.

## Verify the project

```bash
python -m unittest discover -v
```

## Scope and limitations

This is an educational, offline defensive security utility. Process files you own
or are authorized to analyze. It does not send data to external services, perform
live reconnaissance, or automatically remediate production systems. Use human
review and appropriate organizational controls before relying on findings.
