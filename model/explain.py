import numpy as np
from pytorch_grad_cam import GradCAM
from pytorch_grad_cam.utils.image import show_cam_on_image
from pytorch_grad_cam.utils.model_targets import ClassifierOutputTarget


def generate_explanation(model, image, predicted_class):
    input_tensor = image.unsqueeze(0)

    with GradCAM(model=model, target_layers=[model.conv1]) as cam:
        heatmap = cam(input_tensor=input_tensor, targets=[ClassifierOutputTarget(predicted_class)])[0]

    xray = image.squeeze().numpy()
    xray_rgb = np.stack([xray] * 3, axis=-1).astype(np.float32)
    overlay = show_cam_on_image(xray_rgb, heatmap, use_rgb=True)

    central_attention = float(heatmap[7:21, 7:21].sum() / (heatmap.sum() + 1e-8))

    return {
        "xray": xray,
        "heatmap": heatmap,
        "overlay": overlay,
        "central_attention": central_attention,
    }
