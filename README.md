# Pseudonymization and Anonymization: Synthetic Accident Data

This project is a practice environment for data pseudonymization and anonymization. It generates synthetic accident data modeled on DGUV-style records, pseudonymizes direct identifiers, and assesses re-identification risk using k-anonymity. All data is fully synthetic and does not relate to any real individuals.

## Project Structure

```
.
├── src/
│   ├── generate_data.py    # Generates synthetic raw data
│   ├── generate_key.py     # Creates the secret key
│   ├── pseudonymize.py     # Pseudonymizes direct identifiers
│   └── risk_check.py       # Checks k-anonymity
├── data/
│   ├── raw/                # Raw data (not versioned)
│   └── processed/          # Pseudonymized data (not versioned)
├── notebooks/              # Jupyter notebooks (optional)
├── pyproject.toml
└── uv.lock
```

## Requirements

- Python as specified in `pyproject.toml`
- [uv](https://docs.astral.sh/uv/) for dependency management
- Git

## Installation

```bash
git clone [REPOSITORY-URL]
cd [PROJECT-FOLDER]
uv sync
```

## Creating the Key

The key is created once and stored outside the project, in the home directory. The script creates the file with `0o600` permissions and never overwrites an existing file.

```bash
uv run python src/generate_key.py
```

The key must never be committed to the repository, written to logs, or shared.

## Running the Pipeline

```bash
# 1. Generate synthetic raw data
uv run python src/generate_data.py

# 2. Pseudonymize direct identifiers
PSEUDO_KEY="$(cat ~/.pseudo_key)" uv run python src/pseudonymize.py

# 3. Check re-identification risk
uv run python src/risk_check.py
```

For Jupyter Lab:

```bash
PSEUDO_KEY="$(cat ~/.pseudo_key)" uv run jupyter lab
```

## Data Model

| Column | Type | Description | Handling |
|---|---|---|---|
| `unfall_id` | Text | Unique accident ID | Kept |
| `versicherten_nr` | Text | Insured person number | Pseudonymized (HMAC-SHA256) |
| `name` | Text | Person's name | Dropped |
| `geburtsdatum` | Date | Date of birth (ages 16 to 67) | Quasi-identifier |
| `geschlecht` | Text | m, w, or d | Kept |
| `plz` | Text | Postal code | Quasi-identifier |
| `betriebsnummer` | Text | Employer operating number | Kept |
| `unfalldatum` | Date | Accident date (last 3 years) | Kept |
| `wegeunfall` | Boolean | Commuting accident yes/no | Kept |
| `taetigkeit` | Text | Pflege, Montage, Lager, Verwaltung, or Bau | Quasi-identifier |
| `verletzung` | Text | Prellung, Schnittwunde, Fraktur, or Verstauchung | Kept |
| `au_tage` | Integer | Days of work incapacity (0 to 120) | Kept |

## Pseudonymization

Pseudonymization uses HMAC with SHA-256 and a secret key. The steps are:

1. Convert the value to a string
2. Encode the string as bytes
3. Compute HMAC-SHA256 with the key
4. Convert the result to a hex string
5. Truncate to the first 16 characters

Without the key, the pseudonyms cannot be reproduced or reversed. The data still counts as personal data as long as the key exists (Art. 4 No. 5 GDPR).

## Risk Assessment

`risk_check.py` counts how many records share each combination of `geburtsdatum`, `plz`, and `taetigkeit`. The value k is the smallest group size. Small groups are handled through generalization or suppression. The target is a k-value of at least [TARGET-VALUE].

## Security Notes

- `.gitignore` includes `.venv/`, `.env`, and `data/`.
- `pyproject.toml` and `uv.lock` are committed.
- The key is never stored inside the project folder.
- Commands containing the key may end up in shell history. A leading space prevents logging if `HISTCONTROL` is set accordingly.

## Legal Context

Regulation (EU) 2025/327 (EHDS) serves here as a reference for requirements on secondary use and protection against re-identification. This project does not constitute legal advice.

## License

[LICENSE, e.g. MIT]
