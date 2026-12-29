# Final Evaluation Report - MedSecure Triage

## Project Summary

MedSecure Triage is a decision-support prototype that analyses chest X-rays from the PneumoniaMNIST dataset, predicts whether pneumonia is present, explains each prediction with a Grad-CAM heatmap, assigns a triage risk level and records every decision in an audit log. Clinicians remain responsible for all diagnostic and treatment decisions.

## Accuracy Review

The final model was evaluated on all 624 images in the test set.

| Metric | Normal | Pneumonia |
|---|---|---|
| Precision | 0.94 | 0.84 |
| Recall | 0.68 | 0.97 |
| F1 score | 0.79 | 0.90 |

- Overall test accuracy: **86.4%**
- Pneumonia cases correctly detected: **379 of 390**
- Pneumonia cases missed: **11**
- Normal X-rays wrongly flagged as pneumonia: **74 of 234**

Training accuracy was 95.7%, higher than test accuracy. This gap shows the model fits the training images more closely than new images.

The model is weighted towards detecting pneumonia. It misses few pneumonia cases but flags many normal X-rays. For triage this is the safer type of error, because a false alarm only means a healthy scan is reviewed sooner.

## Loss Review

- Over five epochs, training loss for the baseline CNN fell from about 0.39 to about 0.12, showing the model learned from the training data.
- The improved CNN with two convolution layers reached a similar final loss, so the extra complexity did not give a clear improvement.
- The best model was chosen by comparing final training loss. A fairer method is to compare models on the validation set, which is a planned improvement.

## Explainability Findings

- Grad-CAM heatmaps were generated on the model's convolution layer for every prediction in the workflow.
- Across the first 100 test images, an average of **4.2%** of the heatmap fell in the central chest area for correct predictions, compared with **13.3%** for incorrect predictions.
- Because the images are only 28 × 28 pixels, the heatmaps are coarse. They show the general area the model focused on, not fine detail.
- Heatmaps help a reviewer judge whether to trust a prediction, but they do not prove the model's reasoning is medically correct.

## Triage Findings

| Actual | High | Medium | Low |
|---|---|---|---|
| Pneumonia | 352 | 30 | 8 |
| Normal | 41 | 46 | 147 |

- **352 of 390** pneumonia cases (90.3%) were placed in High risk and would be reviewed first.
- **8 of 390** pneumonia cases (2.1%) were placed in Low risk. This is the most important safety figure, because these cases would be reviewed last.
- **147 of 234** normal X-rays (62.8%) were placed in Low risk, while **41** were placed in High risk.
- Setting the Medium threshold at 40% rather than 50% moves uncertain cases up the worklist, trading extra early reviews for fewer late-reviewed pneumonia cases.

## Security and Governance

- The model only loads if its SHA-256 hash matches the trusted hash, and only weights are loaded, so code hidden in a model file cannot run.
- Every triage decision in the workflow is recorded in an audit log with a timestamp, risk level and model version.
- The audit logger only accepts made-up case IDs, so personal data cannot be logged.
- Intended use, human oversight and limitations are documented in `security/responsible_ai.md`.

## Lessons Learned

- Accuracy alone is misleading. Recall for each class showed the model's real behaviour far better than the overall accuracy figure.
- A more complex model does not automatically perform better.
- Explainability builds trust only when its limits are understood, especially at low image resolution.
- Security has to be designed in from the start. Model files can carry code, and logs can leak personal data if they are not controlled.
- Breaking the project into small commits made each part easier to test and document.

## Future Improvements

- Train on higher-resolution chest X-rays for more detailed predictions and heatmaps.
- Select the best model using validation-set recall instead of training loss.
- Balance the classes or adjust the decision threshold to reduce false alarms on normal X-rays.
- Test for bias using a dataset with age, sex and ethnicity labels.
- Build the planned FastAPI web app with role-based access control.
- Deploy to Microsoft Azure with encrypted storage, and send audit logs to Microsoft Sentinel with KQL detection rules.
- Threat-model the full system using STRIDE.
