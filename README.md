# MedSecure Triage

An AI-assisted radiology triage prototype that analyses chest X-rays, explains each prediction with a heatmap and prioritises potentially urgent scans for review, with security and governance built in.

The project combines machine learning, explainable AI, secure software development and data governance.

![End-to-end report](docs/stage-06/end-to-end-report.png)

## Why This Project

Radiology departments face high scan volumes and staff shortages. The UK is short of almost 2,000 radiologists ([Royal College of Radiologists](https://www.rcr.ac.uk/news-policy/latest-updates/nhs-spent-record-14bn-on-short-term-fixes-to-radiologist-shortage-in-past-5-years/)), which can lead to delays and missed early signs of disease.

MedSecure Triage explores how AI could support radiologists by flagging urgent scans first, while keeping sensitive patient data secure. The AI gives input only. The radiologist always makes the final decision.

## Important Notice

This project is for research, learning and portfolio purposes only.

It is not a medical device, has not been clinically validated, and must not be used for diagnosis, treatment decisions or patient care.

All datasets used are publicly available research datasets.

## How It Works

```
Chest X-ray
   → Secure model loading (SHA-256 hash check, weights-only loading)
   → Prediction (Normal or Pneumonia)
   → Confidence score
   → Grad-CAM heatmap
   → Risk category (High, Medium or Low)
   → Explainability report
   → Audit log entry
```

## Features

- **Pneumonia detection:** a convolutional neural network (CNN) built in PyTorch classifies chest X-rays as normal or pneumonia.
- **Explainable AI:** Grad-CAM heatmaps show which parts of each X-ray influenced the prediction.
- **Confidence scoring:** every prediction comes with a confidence percentage.
- **Triage engine:** predictions are converted into High, Medium and Low risk levels with a review priority.
- **Triage dashboard:** cases are shown as a colour-coded worklist, most urgent first.
- **Secure model loading:** the model only loads if its SHA-256 hash matches a trusted hash, and only weights are loaded, so code hidden in a model file cannot run.
- **Audit logging:** every prediction is logged with a timestamp, risk level and model version. Only made-up case IDs are accepted, so personal data cannot be logged.
- **Responsible AI documentation:** intended use, human oversight, data privacy and limitations are documented.

## Results

Evaluated on the 624-image PneumoniaMNIST test set:

| Metric | Normal | Pneumonia |
|---|---|---|
| Precision | 0.94 | 0.84 |
| Recall | 0.68 | 0.97 |
| F1 score | 0.79 | 0.90 |

- Overall test accuracy: **86%**
- **97%** of pneumonia cases were detected (379 of 390).
- **74 of 234** normal X-rays were flagged as pneumonia.

For triage, missing very few pneumonia cases matters more than false alarms, because a false alarm only means a healthy scan is reviewed sooner. The full results are in the [final evaluation report](evaluation/final_evaluation_report.md).

## Screenshots

**Grad-CAM heatmap overlay**

![Heatmap overlay](docs/stage-03/heatmap-overlay.png)

**Explainability report**

![Explainability report](docs/stage-03/explainability-report.png)

**Triage risk distribution**

![Risk distribution](docs/stage-04/risk-distribution.png)

**Confusion matrix**

![Confusion matrix](docs/stage-02/confusion-matrix.png)

## Tech Stack

- **Machine learning:** Python, PyTorch, torchvision
- **Dataset:** MedMNIST (PneumoniaMNIST)
- **Explainability:** Grad-CAM (pytorch-grad-cam)
- **Data and evaluation:** pandas, NumPy, scikit-learn
- **Visualisation:** Matplotlib, seaborn
- **Security:** SHA-256 integrity checking, weights-only model loading, audit logging

## Installation

1. Clone the repository:

```bash
git clone https://github.com/Maliyka-L/MedSecure-Triage.git
cd MedSecure-Triage
```

2. Create and activate a virtual environment:

```bash
python -m venv venv
venv\Scripts\activate
```

On macOS or Linux, use `source venv/bin/activate` instead.

3. Install the requirements:

```bash
pip install -r requirements.txt
```

The PneumoniaMNIST dataset downloads automatically the first time a notebook runs.

## Usage

Run the notebooks in order from the `notebooks/` folder:

| Notebook | What it does |
|---|---|
| `stage1_medmnist_exploration.ipynb` | Explores the dataset |
| `stage2_pneumonia_model.ipynb` | Trains the CNN and saves `model/best_pneumonia_model.pth` |
| `stage3_gradcam_explainability.ipynb` | Generates heatmaps, confidence scores and explainability reports |
| `stage4_triage_simulation.ipynb` | Builds the risk categories, triage logic and dashboard |
| `stage5_security_governance.ipynb` | Creates the trusted model hash, tests secure loading and audit logging |
| `stage6_end_to_end.ipynb` | Runs the full workflow and writes the final evaluation report |

The model file is not stored on GitHub, so Stage 2 must be run first. Stage 5 then creates the trusted hash for your copy of the model.

## Roadmap

- [x] Stage 1: Dataset exploration with MedMNIST
- [x] Stage 2: Pneumonia detection model
- [x] Stage 3: Explainable AI (Grad-CAM heatmaps and confidence scores)
- [x] Stage 4: Triage simulation and dashboard
- [x] Stage 5: Security and governance
- [x] Stage 6: End-to-end testing and evaluation

## Future Improvements

- Train on higher-resolution chest X-rays.
- Select the best model using the validation set.
- Reduce false alarms on normal X-rays.
- Test for bias using a dataset with demographic labels.
- Build a FastAPI web app with role-based access control.
- Deploy to Microsoft Azure (App Service, Blob Storage, Key Vault, Entra ID).
- Send audit logs to Microsoft Sentinel and write KQL detection rules.
- Threat-model the full system using STRIDE.

## Repository Structure

- `notebooks/` - stage-by-stage notebooks
- `model/` - model architecture, secure loader, triage logic, Grad-CAM explanation, audit logger and pipeline
- `security/` - trusted model hash and responsible AI documentation
- `evaluation/` - classification report, triage dashboard and final evaluation report
- `docs/` - screenshots and stage summaries

## Responsible AI

How the system should and should not be used, human oversight, data privacy and model limitations are covered in [security/responsible_ai.md](security/responsible_ai.md).

## Datasets

This project uses **PneumoniaMNIST** from the MedMNIST collection, licensed under CC BY 4.0. PneumoniaMNIST is based on a dataset of paediatric chest X-rays published by Kermany et al. (2018).

- Jiancheng Yang, Rui Shi, Donglai Wei, Zequan Liu, Lin Zhao, Bilian Ke, Hanspeter Pfister and Bingbing Ni. "MedMNIST v2 - A large-scale lightweight benchmark for 2D and 3D biomedical image classification." *Scientific Data*, 2023. [medmnist.com](https://medmnist.com/)
- Daniel S. Kermany et al. "Identifying Medical Diagnoses and Treatable Diseases by Image-Based Deep Learning." *Cell*, 2018.

## Project Status

✅ Complete prototype. Future improvements are listed above.

## Author

Maliyka - [GitHub](https://github.com/Maliyka-L)
