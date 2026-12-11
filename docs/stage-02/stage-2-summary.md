# Stage 2 - Pneumonia Detection Model

## Objective

The aim of Stage 2 was to build, train and evaluate machine learning models capable of classifying chest X-ray images as either normal or pneumonia.

This stage focused on creating a working AI model, evaluating its performance and comparing different architectures.

---

## Activities Completed

- Built an initial convolutional neural network (CNN).
- Created a complete training pipeline.
- Trained the model using PneumoniaMNIST.
- Monitored training loss.
- Measured training accuracy.
- Saved and reloaded trained model weights.
- Generated predictions on test images.
- Evaluated model outputs.
- Created a confusion matrix.
- Generated a classification report.
- Developed an improved CNN architecture.
- Compared baseline and improved models.

---

## Baseline CNN Architecture

The initial model contained:

- One convolution layer
- ReLU activation
- Max pooling
- Two fully connected layers

The architecture was successfully trained and produced meaningful predictions on chest X-ray images.

---

## Training Results

### Training Loss

The model demonstrated decreasing loss across training epochs, indicating successful learning.

### Training Accuracy

Training accuracy exceeded 95%.

This suggested that the model successfully learned patterns within the dataset.

---

## Prediction Testing

A prediction pipeline was created which:

- Accepted an image.
- Passed the image through the model.
- Generated a classification prediction.
- Returned a human-readable result.

Example outputs included:

- Normal
- Pneumonia

---

## Model Evaluation

### Confusion Matrix

A confusion matrix was created to examine:

- True positives
- False positives
- True negatives
- False negatives

This provided a more detailed understanding of model performance than accuracy alone.

### Classification Report

Additional metrics were generated, including:

- Precision
- Recall
- F1 Score

These metrics provide a more balanced assessment than overall accuracy.

---

## Improved CNN Experiment

An enhanced CNN architecture was created containing:

- Two convolution layers
- Additional feature extraction capability
- Increased model complexity

The improved model was trained and compared against the baseline architecture.

---

## Model Comparison

### Baseline CNN

Final Loss:

0.1138

### Improved CNN

Final Loss:

0.1161

### Result

The baseline CNN achieved a slightly lower final loss value and therefore remained the best-performing model during Stage 2.

This demonstrated that increasing model complexity does not automatically improve performance.

---

## Challenges Encountered

### Model Development

Additional testing was required to ensure tensor shapes matched layer dimensions.

### Training Pipeline

Training loops, optimizers and loss functions had to be configured correctly before successful training could occur.

### Model Evaluation

Performance metrics required additional tooling beyond basic accuracy measurements.

---

## What I Learned

- How convolutional neural networks process image data.
- How loss functions guide model training.
- How optimizers update model weights.
- How accuracy differs from loss.
- How confusion matrices are interpreted.
- How classification reports are generated.
- How model architectures can be compared experimentally.

---

## Evidence

### Screenshots

- cnn-architecture.png
- model-input-output.png
- training-loss-graph.png
- training-accuracy.png
- prediction-example.png
- confusion-matrix.png
- classification-report.png
- improved-cnn-architecture.png
- model-comparison-chart.png

---

## Outcome

Stage 2 produced a functioning pneumonia classification model capable of making predictions on chest X-ray images.

The project now has a trained machine learning foundation ready for explainability and heatmap generation.

---

## Next Stage

Stage 3 will focus on:

- Grad-CAM heatmaps
- Explainable AI
- Confidence scoring
- Visual interpretation of predictions