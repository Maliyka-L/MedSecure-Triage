# Stage 5 - Security and Governance

## Objective

The aim of Stage 5 was to protect the model and the triage workflow, and to document how the system should be used responsibly.

This stage focused on secure model loading, audit logging, data protection and responsible AI documentation.

---

## Activities Completed

- Moved the CNN architecture into a reusable module.
- Built a secure model loader.
- Created a trusted SHA-256 hash of the model file.
- Tested loading a trusted model.
- Tested loading a missing model file.
- Tested loading a tampered model file.
- Tested loading a file from outside the trusted folder.
- Moved the Stage 4 triage functions into a reusable module.
- Built an audit logger for predictions.
- Logged five triage cases to an audit log.
- Tested that personal data is refused by the logger.
- Excluded audit logs from GitHub.
- Wrote responsible AI documentation.

---

## Project Structure

Code that was previously repeated in each notebook was moved into the `model/` folder:

- `cnn.py` - the PneumoniaCNN architecture
- `secure_loader.py` - secure model loading
- `triage.py` - prediction, risk categorisation and triage logic
- `audit_logger.py` - audit logging

This makes the code easier to reuse and test across stages.

---

## Secure Model Loading

### Why It Matters

`.pth` model files can contain code, so loading an untrusted or changed model file is a security risk.

### Security Checks

The secure loader:

- Only loads `.pth` or `.pt` files from the trusted `model/` folder.
- Checks the file's SHA-256 hash matches a trusted hash saved earlier.
- Compares hashes using `hmac.compare_digest`.
- Loads weights only (`weights_only=True`), so no code inside the file can run.

### Trusted Hash

The hash is a fingerprint of the model file. Any change to the file, even one byte, changes the hash.

The trusted hash is saved in `security/trusted_model_hash.txt` and committed to GitHub, while the model file itself is excluded by `.gitignore`.

---

## Security Testing

| Test | Expected result | Result |
|---|---|---|
| Trusted model | Loads | Passed |
| Missing model file | Blocked | Passed |
| Tampered model file (one byte added) | Blocked - hash mismatch | Passed |
| File outside the trusted folder | Blocked | Passed |

All four tests behaved as expected.

---

## Audit Logging

Every prediction is recorded in `logs/audit_log.csv`.

### What Is Logged

- Timestamp (UTC)
- Event
- Case ID
- Prediction
- Confidence
- Risk category
- Model version (first 12 characters of the hash)
- Analyst ID

### Results

Five cases were triaged and logged successfully, and the audit log was displayed as a table.

---

## Data Protection

### Case ID Validation

The logger only accepts case IDs in the format `CASE-0001`.

When the name "John Smith" was passed in as a case ID, the logger refused it and the entry was blocked.

This means patient names or details can never end up in the audit log.

### Logs Kept Private

The `logs/` folder was added to `.gitignore`, so audit logs are never uploaded to GitHub.

---

## Responsible AI Documentation

A responsible AI document was written in `security/responsible_ai.md`, covering:

- Intended use
- Human oversight
- Decision-support disclaimer
- Data privacy
- Security controls
- Model limitations
- Future improvements

### Key Points

- MedSecure Triage is a research prototype, not a medical device.
- The model only suggests a review order. A radiologist makes every diagnosis.
- Real patient data would be special category health data under UK GDPR.
- Known limitations include low image resolution, false alarms on normal X-rays, missed pneumonia cases and possible shortcut learning.

---

## Challenges Encountered

### Importing Project Modules

The notebooks are inside the `notebooks/` folder, so the project folder had to be added to the Python path before the `model` package could be imported.

### Package Setup

An empty `__init__.py` file was needed so Python would treat the `model/` folder as a package.

### Hidden Files

The `.gitignore` file is hidden by default in File Explorer, so hidden items had to be shown before it could be edited.

---

## What I Learned

- Why model files can be a security risk.
- How SHA-256 hashes detect changes to a file.
- How to compare hashes safely with `hmac.compare_digest`.
- Why `weights_only=True` makes model loading safer.
- How to restrict file loading to a trusted folder.
- How audit logs create accountability for AI decisions.
- How input validation can keep personal data out of logs.
- How UK GDPR applies to health data.
- Why responsible AI documentation is important in healthcare.

---

## Evidence

### Screenshots

- trusted-hash.png
- security-tests_01.png
- security-tests_02.png
- security-tests_03.png
- audit-logging.png
- personal-data-blocked.png
- security-controls.png
- model-limitations.png

### Files

- model/secure_loader.py
- model/audit_logger.py
- model/triage.py
- security/trusted_model_hash.txt
- security/responsible_ai.md

---

## Outcome

Stage 5 made the system more secure and accountable.

The model can only be loaded if it is trusted and unchanged, every prediction is logged without personal data, and the system's intended use and limits are clearly documented.

---

## Next Stage

Stage 6 will focus on:

- End-to-end workflow testing
- README documentation
- Final evaluation report
