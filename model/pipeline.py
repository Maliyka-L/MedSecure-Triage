import matplotlib.pyplot as plt

from model.audit_logger import log_prediction
from model.explain import generate_explanation
from model.triage import triage_case


def run_medsecure_pipeline(model, model_hash, image, case_id, log_path):
    case = triage_case(model, image, case_id)

    explanation = generate_explanation(model, image, case["predicted_class"])

    log_prediction(
        log_path,
        case["case_id"],
        case["prediction"],
        case["confidence"],
        case["risk"],
        model_hash,
    )

    report = {
        **case,
        "heatmap_generated": True,
        "central_attention": round(explanation["central_attention"] * 100, 1),
        "logged": True,
    }

    return report, explanation


def plot_report(report, explanation, save_path=None):
    fig, axes = plt.subplots(1, 3, figsize=(12, 4.5))

    axes[0].imshow(explanation["xray"], cmap="gray")
    axes[0].set_title("Original X-ray")
    axes[1].imshow(explanation["heatmap"], cmap="jet")
    axes[1].set_title("Grad-CAM Heatmap")
    axes[2].imshow(explanation["overlay"])
    axes[2].set_title("Overlay")

    for ax in axes:
        ax.axis("off")

    fig.suptitle(
        f"{report['case_id']} | {report['prediction']} ({report['confidence']}%) | "
        f"{report['risk']} risk - {report['recommendation']}"
    )

    plt.tight_layout(rect=[0, 0, 1, 0.93])

    if save_path:
        plt.savefig(save_path, bbox_inches="tight")

    plt.show()
