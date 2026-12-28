# Responsible AI - MedSecure Triage

This document explains how MedSecure Triage is intended to be used, how human oversight works, how data is protected and what the model's limitations are.

## Intended Use

MedSecure Triage is a research and learning prototype. It suggests the order in which chest X-rays could be reviewed, so scans more likely to show pneumonia are looked at first.

It is not a medical device, has not been clinically validated and must not be used for diagnosis, treatment decisions or patient care.

## Human Oversight

- The model only suggests a review priority. A qualified radiologist makes every diagnosis.
- Every prediction is shown with a confidence score and a Grad-CAM heatmap, so the reviewer can see why the model made its suggestion and judge whether to trust it.
- Scans the model is unsure about are placed in Medium risk rather than Low risk, so uncertain cases are reviewed sooner.
- The model never removes a scan from the worklist. Low risk scans are still reviewed, just later in the order.

## Decision-Support Disclaimer

The outputs of MedSecure Triage are decision support only. They do not replace clinical judgement, and a high confidence score does not mean the prediction is correct.

## Data Privacy

- The project uses PneumoniaMNIST, a public research dataset of anonymised chest X-rays. No real patient data is used.
- Cases are identified by made-up IDs such as CASE-0001. The audit logger refuses any other format, so names or other personal details cannot be logged.
- Audit logs are stored locally in `logs/` and are excluded from GitHub by `.gitignore`.
- If this system were ever used with real patient data, that data would be special category health data under UK GDPR. It would need a lawful basis, a Data Protection Impact Assessment, encryption, strict access control and a defined retention period.

## Security Controls

| Control | Purpose |
|---|---|
| SHA-256 model hash check | Refuses to load a model file that has been changed |
| `weights_only=True` loading | Stops code hidden inside a model file from running |
| Trusted folder and file type check | Only loads `.pth` or `.pt` files from the `model/` folder |
| Audit logging | Records every prediction with a timestamp, risk level and model version |
| Case ID validation | Keeps personal data out of the audit log |

## Model Limitations

- **Low image resolution.** Images are 28 × 28 pixels, far smaller than real clinical X-rays, so fine details are lost and Grad-CAM heatmaps are coarse.
- **Many false alarms on normal X-rays.** On the test set the model correctly identified 97% of pneumonia cases but only 68% of normal cases. Around a third of normal X-rays were flagged as pneumonia.
- **Missed cases still happen.** 11 of the 390 pneumonia cases in the test set were predicted as normal. With the triage thresholds, 8 of these (2.1%) were still placed in Low risk and would be reviewed last.
- **Possible shortcut learning.** In Stage 3, the Grad-CAM heatmaps showed 0.0% central attention on the test images, meaning the model focused on the edges of the X-rays rather than the lungs. The model may be relying on borders or markers instead of medical features.
- **One dataset only.** The model has only been tested on PneumoniaMNIST and may perform worse on X-rays from other hospitals or scanners.
- **No demographic data.** The dataset has no age, sex or ethnicity labels, so the model cannot be checked for bias between patient groups.
- **Two classes only.** The model only separates normal from pneumonia. It cannot detect any other condition.
- **Heatmaps are an aid, not proof.** Grad-CAM shows where the model focused, not whether its reasoning is medically correct.

## Future Improvements

- Train on higher-resolution X-rays.
- Select the best model using the validation set rather than training loss.
- Investigate the edge-focused heatmaps, for example by cropping image borders, and retest central attention.
- Test for bias using a dataset with demographic labels.
- Add role-based access control and encrypted storage before any use with real data.
