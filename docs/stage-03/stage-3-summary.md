# Stage 3 - Grad-CAM Explainability

## Objective

The aim of Stage 3 was to make the pneumonia detection model explainable, so its predictions could be understood rather than accepted blindly.

This stage focused on generating Grad-CAM heatmaps, overlaying them on chest X-rays, adding confidence scores and producing an explainability report for each case.

---

## Activities Completed

- Installed and configured the Grad-CAM library.
- Loaded the best model from Stage 2.
- Initialised Grad-CAM on the model's convolution layer.
- Generated the first Grad-CAM heatmap.
- Overlaid heatmaps on chest X-ray images.
- Tested Grad-CAM across multiple X-rays.
- Measured central attention for each heatmap.
- Added softmax confidence scores to predictions.
- Compared confidence for correct and incorrect predictions.
- Built an explainability report for individual cases.
- Saved an example report to the evaluation folder.

---

## Grad-CAM Setup

### Target Layer

conv1 was selected as the target layer, as it is the only convolution layer in the model.

### Gradients

Grad-CAM needs gradients to work, so heatmaps were generated outside `torch.no_grad()`.

### Heatmap Output

Each heatmap was 28 × 28 pixels with values between 0 and 1.

Because the images are low resolution, the heatmaps are coarse and blocky.

---

## Heatmap Overlay

The heatmap was combined with the original X-ray so the model's focus could be seen in context.

The grayscale X-ray was copied into three colour channels, as `show_cam_on_image` expects an RGB image with values between 0 and 1.

- Red areas had the most influence on the prediction.
- Blue areas had the least influence.

---

## Multi-Image Testing

Grad-CAM was tested on three types of case:

- Correct pneumonia
- Correct normal
- Misclassified

### Central Attention

Central attention measures how much of the heatmap falls in the middle of the image, where the lungs are.

All three test images scored 0.0% central attention.

This means the model's attention was focused on the edges of the image rather than the lungs.

---

## Confidence Scoring

### Method

Softmax was used to convert the model's two raw outputs into probabilities that add up to 100%.

The confidence score is the probability of the predicted class.

### Results

Average confidence when correct:

94.0%

Average confidence when incorrect:

82.0%

Two normal X-rays were predicted as pneumonia with over 99% confidence.

This showed that high confidence does not always mean a correct prediction.

---

## Explainability Report

A report was created for each case containing:

- Case ID
- Prediction
- Confidence
- Heatmap status
- Central attention
- Summary

### Example Case

CASE-0001 was predicted as pneumonia with 99.9% confidence, and the prediction was correct.

However, central attention was 0.0%, so the report flagged that the explanation should be treated with caution.

---

## Key Findings

### Shortcut Learning

The heatmaps suggest the model may be relying on features near the image edges, such as borders or markers, rather than the lungs.

This is known as shortcut learning. A model can achieve high accuracy while looking at the wrong areas.

### Confidence Is Not Enough

The model was highly confident on some incorrect predictions.

Confidence scores and heatmaps should support a radiologist's decision, not replace it.

---

## Challenges Encountered

### Library Installation

The Grad-CAM package is installed as `grad-cam` but imported as `pytorch_grad_cam`.

### Image Format

The overlay function required RGB images, so grayscale X-rays had to be converted first.

### Low Resolution

The 28 × 28 images produced blocky heatmaps, which made fine detail difficult to interpret.

---

## What I Learned

- How Grad-CAM uses gradients to show which areas influenced a prediction.
- How to choose a target layer for Grad-CAM.
- How to overlay heatmaps on medical images.
- How softmax converts model outputs into probabilities.
- Why high confidence does not guarantee a correct prediction.
- How shortcut learning can be detected through explainability.
- Why explainability is important for trust in medical AI.

---

## Evidence

### Screenshots

- gradcam-import.png
- best-model-loaded.png
- gradcam-initialised.png
- original-xray.png
- first-heatmap.png
- gradcam-output.png
- heatmap-overlay.png
- image1-heatmap.png
- image2-heatmap.png
- image3-heatmap.png
- multi-image-heatmaps.png
- central-attention-table.png
- confidence-score-output.png
- confidence-comparison.png
- explainability-report.png
- report-saved.png

### Files

- evaluation/explainability_report_example.txt

---

## Outcome

Stage 3 made the model's predictions explainable through heatmaps, confidence scores and case reports.

It also revealed that the model may be focusing on the wrong areas of the X-ray, which is an important finding for a medical AI system.

---

## Next Stage

Stage 4 will focus on:

- Risk categorisation
- Automated triage logic
- Patient case testing
- A triage dashboard