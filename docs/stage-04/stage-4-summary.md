# Stage 4 - Triage Simulation

## Objective

The aim of Stage 4 was to turn the model's predictions into triage priorities, so the chest X-rays most likely to show pneumonia are reviewed first.

This stage focused on risk categorisation, automated triage logic, testing the system on patient cases and building a triage dashboard.

The model never makes the final decision. It only suggests the order in which a radiologist reviews scans.

---

## Activities Completed

- Created a new Stage 4 triage notebook.
- Defined High, Medium and Low risk thresholds.
- Built a function to convert pneumonia probability into a risk level.
- Tested the risk thresholds against boundary values.
- Linked each risk level to a priority and recommendation.
- Built an automated triage function for individual cases.
- Triaged 20 test cases with case IDs.
- Ran the full test set through the triage system.
- Created a crosstab of actual labels against risk levels.
- Added a safety check for missed pneumonia cases.
- Built a sorted, colour-coded triage dashboard.
- Created a risk distribution chart.
- Saved the dashboard to the evaluation folder.

---

## Risk Categorisation

Each prediction was given a risk level based on the model's pneumonia probability.

| Risk | Pneumonia probability | Priority | Recommendation |
|---|---|---|---|
| High | 85% or more | 1 | Urgent - review first |
| Medium | 40% to 84.9% | 2 | Review soon - model uncertain or moderate risk |
| Low | Under 40% | 3 | Routine - review in standard order |

### Threshold Choice

Medium starts at 40%, not 50%, on purpose.

A scan the model calls "Normal" with low confidence is still reviewed sooner, because missing pneumonia is worse than reviewing a healthy scan early.

### Boundary Testing

The thresholds were tested on values either side of each boundary (39.9, 40, 84.9 and 85), and every value was placed in the correct risk level.

---

## Automated Triage Logic

A triage function was created which:

- Accepted a chest X-ray and case ID.
- Generated a prediction and confidence score.
- Calculated the risk level.
- Returned a priority and recommendation.

### Example Case

CASE-0001 was predicted as pneumonia with 99.9% confidence.

It was placed in High risk with priority 1: "Urgent - review first".

### Case IDs

Case IDs such as CASE-0001 are made up. No real patient details are used anywhere in the triage workflow.

---

## Patient Case Testing

### 20 Test Cases

The first 20 test images were triaged:

- 17 cases were placed in High risk.
- 1 case was placed in Medium risk.
- 2 cases were placed in Low risk.

Two normal X-rays (CASE-0002 and CASE-0010) were placed in High risk with over 99% confidence.

CASE-0018 was a real pneumonia case with only 53.5% confidence, so it was placed in Medium risk rather than High.

### Full Test Set

All 624 test images were triaged.

| Actual | High | Medium | Low |
|---|---|---|---|
| Normal | 41 | 46 | 147 |
| Pneumonia | 352 | 30 | 8 |

### Safety Check

Pneumonia cases placed in Low risk:

8 of 390 (2.1%)

Normal cases placed in High risk:

41 of 234 (17.5%)

### Result

The Stage 2 model missed 11 pneumonia cases when using a simple Normal or Pneumonia prediction.

Using the 40% Medium threshold, only 8 pneumonia cases were placed in Low risk. The other 3 were moved into Medium risk, so they would be reviewed sooner.

This shows that the threshold choice made the triage system safer than the raw prediction alone.

---

## Triage Dashboard

A dashboard was created showing:

- Case ID
- Prediction
- Confidence
- Pneumonia probability
- Risk
- Priority
- Recommendation

Cases were sorted by priority and then by pneumonia probability, so the most urgent cases appear at the top.

Each row was colour-coded by risk:

- Red = High
- Amber = Medium
- Green = Low

A bar chart was created to show the number of cases at each risk level, and the dashboard was saved as a CSV file.

---

## Key Findings

### Missed Pneumonia

8 pneumonia cases (2.1%) were still placed in Low risk. In a real system these would be reviewed last, so this is the most important number to reduce.

### False Alarms

41 normal X-rays (17.5%) were placed in High risk. This would add extra workload for radiologists, but it is safer than missing pneumonia.

### Model Bias

The model leans heavily towards predicting pneumonia, which matches the Stage 2 results where normal recall was lower than pneumonia recall.

---

## Challenges Encountered

### Choosing Thresholds

The thresholds had to balance missed pneumonia cases against false alarms. There is no perfect threshold, only a trade-off.

### File Syncing

The project folder is synced with OneDrive, which locked files during copying and caused a read error when staging a saved image in Git.

The issue was resolved by pausing OneDrive while working on the project.

### Displaying the Dashboard

Pandas Styler was used for colour-coding, which only displays inside the notebook and not in plain text output.

---

## What I Learned

- How model probabilities can be turned into risk levels.
- How thresholds affect the balance between missed cases and false alarms.
- Why missing pneumonia is more serious than a false alarm in triage.
- How to build automated decision logic around a model.
- How to use crosstabs to evaluate results across a full test set.
- How to sort, colour-code and export results with pandas.
- Why AI should support clinicians rather than replace them.

---

## Evidence

### Screenshots

- risk-thresholds.png
- triage-logic.png
- risk-crosstab.png
- safety-check.png
- triage-dashboard.png
- risk-distribution.png

### Files

- evaluation/triage_dashboard.csv

---

## Outcome

Stage 4 turned the model's predictions into a working triage simulation with risk levels, priorities and a sorted dashboard.

The system placed 97.9% of pneumonia cases in Medium or High risk, so most real cases would be reviewed early.

---

## Next Stage

Stage 5 will focus on:

- Secure model loading
- Model hash verification
- Audit logging
- Responsible AI framework
