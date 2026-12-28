import torch

CLASSES = {0: "Normal", 1: "Pneumonia"}

HIGH_RISK_THRESHOLD = 85
MEDIUM_RISK_THRESHOLD = 40

TRIAGE_ACTIONS = {
    "High": {"priority": 1, "recommendation": "Urgent - review first"},
    "Medium": {"priority": 2, "recommendation": "Review soon - model uncertain or moderate risk"},
    "Low": {"priority": 3, "recommendation": "Routine - review in standard order"},
}


def predict_with_confidence(model, image):
    with torch.no_grad():
        outputs = model(image.unsqueeze(0))
        probabilities = torch.softmax(outputs, dim=1)[0]

    predicted_class = probabilities.argmax().item()

    return {
        "predicted_class": predicted_class,
        "prediction": CLASSES[predicted_class],
        "confidence": probabilities[predicted_class].item() * 100,
        "pneumonia_probability": probabilities[1].item() * 100,
    }


def categorise_risk(pneumonia_probability):
    if pneumonia_probability >= HIGH_RISK_THRESHOLD:
        return "High"
    if pneumonia_probability >= MEDIUM_RISK_THRESHOLD:
        return "Medium"
    return "Low"


def triage_case(model, image, case_id):
    result = predict_with_confidence(model, image)
    risk = categorise_risk(result["pneumonia_probability"])

    return {
        "case_id": case_id,
        "predicted_class": result["predicted_class"],
        "prediction": result["prediction"],
        "confidence": round(result["confidence"], 1),
        "pneumonia_probability": round(result["pneumonia_probability"], 1),
        "risk": risk,
        "priority": TRIAGE_ACTIONS[risk]["priority"],
        "recommendation": TRIAGE_ACTIONS[risk]["recommendation"],
    }
