# NIST 800-53 Rev 5 Control Lookup
This is a command-line tool for searching NIST SP 800-53 Revision 5 security controls by ID, family, or keyword. It's made to return the control title, family, baseline impact levels, full description, and related controls.

## Why this exists

ISSOs and assessors reference 800-53 controls constantly in System Security Plans (SSPs), Security Assessment Reports (SARs), POA&Ms, and continuous monitoring artifacts. A fast local lookup beats clicking through the NIST website on every reference/sifitng through comntrols in an excel, and building the tool reinforces fluency with the control families.

##Note
This tools development is in-progress

## Example

```
$ python lookup.py AC-7

[AC-7] Unsuccessful Logon Attempts
Family: Access Control
Baselines: LOW, MODERATE, HIGH

Enforce a limit of consecutive invalid logon attempts by a user during a
defined time period; and automatically lock the account or node until released
by an administrator, or delay next logon prompt, when the maximum number of
unsuccessful attempts is exceeded.

Related controls: AC-2, AC-9, AU-2, AU-6, IA-5
----------------------------------------------------------------------
```

## Usage

```bash
python lookup.py AC-7                      # look up one control by ID
python lookup.py --family "Access Control" # all controls in a family
python lookup.py --search audit            # keyword search
python lookup.py --list                    # compact list of every control
```

Short flags `-f`, `-s`, `-l` also work.

## How it works

The control catalog lives in `controls.json` — a simplified, flat version of the schema NIST publishes in OSCAL format. Each control has an `id`, `family`, `title`, `description`, `related` list, and `baselines`. The script loads the JSON, then offers four query modes (exact ID, family substring, keyword search across title + description, and full list) through an `argparse` CLI.

## Files

| File | Purpose |
|------|---------|
| `lookup.py` | The CLI tool |
| `controls.json` | Control catalog (14 commonly-cited controls) |

## Extending it

The real NIST OSCAL catalog (github.com/usnistgov/oscal-content) contains all 1,000+ controls in a richer nested format. A natural next step is writing a converter that reads the official OSCAL JSON and emits the simpler schema this tool uses. Other ideas: add Control Correlation Identifier (CCI) mapping for DoD work, a `--baseline LOW|MODERATE|HIGH` filter, or JSON/CSV output for piping into other tools.

## Maps to

This is a reference utility rather than an implementation of a single control, but it directly supports the assessment and documentation activities behind CA-2 (Control Assessments), CA-5 (POA&M), and the SSP development process.

## Requirements

Python 3.8+. Standard library only — no dependencies.
