import hashlib
import hmac
import os

import torch

from model.cnn import PneumoniaCNN

TRUSTED_MODEL_DIR = os.path.normcase(os.path.dirname(os.path.realpath(__file__)))
ALLOWED_EXTENSIONS = (".pth", ".pt")


class ModelSecurityError(Exception):
    pass


def calculate_sha256(file_path):
    sha256 = hashlib.sha256()
    with open(file_path, "rb") as file:
        for chunk in iter(lambda: file.read(8192), b""):
            sha256.update(chunk)
    return sha256.hexdigest()


def save_trusted_hash(model_path, hash_path):
    model_hash = calculate_sha256(model_path)
    os.makedirs(os.path.dirname(os.path.abspath(hash_path)), exist_ok=True)
    with open(hash_path, "w") as file:
        file.write(model_hash)
    return model_hash


def _check_model_path(model_path):
    real_path = os.path.normcase(os.path.realpath(model_path))

    if os.path.commonpath([real_path, TRUSTED_MODEL_DIR]) != TRUSTED_MODEL_DIR:
        raise ModelSecurityError("Model file is outside the trusted model folder.")

    if not real_path.endswith(ALLOWED_EXTENSIONS):
        raise ModelSecurityError("Model file type is not allowed.")

    if not os.path.isfile(real_path):
        raise FileNotFoundError(f"Model file not found: {model_path}")

    return real_path


def load_model_securely(model_path, hash_path):
    real_path = _check_model_path(model_path)

    if not os.path.isfile(hash_path):
        raise ModelSecurityError("No trusted hash found. The model cannot be verified.")

    with open(hash_path) as file:
        expected_hash = file.read().strip()

    actual_hash = calculate_sha256(real_path)

    if not hmac.compare_digest(actual_hash, expected_hash):
        raise ModelSecurityError("Model hash does not match the trusted hash. The file may have been changed.")

    state_dict = torch.load(real_path, map_location="cpu", weights_only=True)

    model = PneumoniaCNN()
    model.load_state_dict(state_dict)
    model.eval()

    return model, actual_hash
