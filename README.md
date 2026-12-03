# MedSecure Triage

An AI-assisted radiology triage prototype that analyses chest X-rays and prioritises potentially urgent scans for review.

The system is designed as a research and learning project combining machine learning, secure software development, cloud technologies, data governance and security monitoring.

## Why This Project

Radiology departments face high scan volumes and staff shortages. The UK is short of almost 2,000 radiologists ([Royal College of Radiologists](https://www.rcr.ac.uk/news-policy/latest-updates/nhs-spent-record-14bn-on-short-term-fixes-to-radiologist-shortage-in-past-5-years/)), which can lead to delays and missed early signs of disease.

MedSecure Triage explores how AI could support radiologists by flagging urgent scans first, while keeping sensitive patient data secure. The AI gives input only. The radiologist always makes the final decision.

## Important Notice

This project is for research, learning and portfolio purposes only.

It is not a medical device, has not been clinically validated, and must not be used for diagnosis, treatment decisions or patient care.

All datasets used are publicly available research datasets.

## Planned Features

- Chest X-ray analysis
- Pneumonia detection
- Grad-CAM explainability heatmaps
- Triage queue prioritisation
- Radiologist review workflow
- Audit logging
- Azure deployment
- Microsoft Sentinel monitoring
- STRIDE threat modelling
- Security detections using KQL

## Tech Stack

- **Machine learning:** Python, PyTorch, MONAI
- **Explainability:** Grad-CAM
- **Medical imaging:** pydicom
- **Application:** FastAPI
- **Cloud:** Microsoft Azure (App Service, Blob Storage, Key Vault, Entra ID)
- **Security monitoring:** Microsoft Sentinel, KQL
- **Security testing:** OWASP ZAP

## Roadmap

- [ ] Stage 1: Learn the basics with MedMNIST
- [ ] Stage 2: Pneumonia detection model on chest X-rays
- [ ] Stage 3: Grad-CAM heatmaps and confidence scores
- [ ] Stage 4: Triage web app
- [ ] Stage 5: Security layer (encryption, RBAC, audit logs, Sentinel detections)
- [ ] Stage 6: Testing, accuracy and bias evaluation
- [ ] Stage 7: Expand to further scan types

## Repository Structure

- `notebooks/` - model training notebooks
- `model/` - machine learning code
- `app/` - FastAPI application
- `security/` - threat modelling and governance
- `evaluation/` - testing and bias analysis
- `docs/` - diagrams and screenshots

## Datasets

To be added, with credit to each dataset's source.

## Project Status

🚧 Early planning and development.

## Author

Maliyka - [GitHub](https://github.com/Maliyka-L)