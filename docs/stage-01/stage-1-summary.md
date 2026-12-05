# Stage 1 - MedMNIST Exploration

## Objective

The aim of Stage 1 was to learn how to work with a medical imaging dataset before building any machine learning models.

This stage focused on understanding the structure of the PneumoniaMNIST dataset, exploring sample images, analysing dataset statistics and preparing the data for training.

## Activities Completed

- Installed and configured MedMNIST.
- Downloaded the PneumoniaMNIST dataset.
- Loaded training, validation and test datasets.
- Displayed sample chest X-ray images.
- Examined dataset labels and classifications.
- Analysed dataset size and class distribution.
- Checked image dimensions.
- Converted images into PyTorch tensors.
- Created DataLoaders for training, validation and testing.

## Dataset Information

### Labels

The dataset uses binary classification:

- 0 = Normal
- 1 = Pneumonia

### Image Format

- Grayscale images
- Resolution: 28 × 28 pixels

### Dataset Splits

The dataset was divided into:

- Training set
- Validation set
- Test set

These separate datasets will be used later to train, validate and evaluate the model.

## Key Findings

### Dataset Structure

The dataset loaded successfully and contained labelled chest X-ray images suitable for a binary classification problem.

### Class Distribution

The number of normal and pneumonia images was analysed to understand the balance of the dataset before training.

A class distribution chart was generated to visualise the dataset composition.

### Data Preparation

Images were converted from PIL Image objects into PyTorch tensors.

DataLoaders were then created to allow the model to process batches of images during training and evaluation.

## Challenges Encountered

### Jupyter Environment Setup

Additional packages were required to run notebook cells successfully.

### Image Display Error

An error occurred when using `.squeeze()` on a PIL Image object.

The issue was resolved by displaying the image directly with Matplotlib.

### Variable Scope

After restarting the notebook kernel, previously created variables were unavailable and needed to be reloaded by rerunning earlier cells.

## What I Learned

- How medical image datasets are structured.
- How MedMNIST datasets can be downloaded and loaded.
- How labels are stored in a machine learning dataset.
- How to visualise chest X-ray images using Matplotlib.
- How to analyse dataset composition before model training.
- How image transformations convert data into tensors.
- How DataLoaders prepare data for machine learning workflows.

## Evidence

### Screenshots

- dataset-preview.png
- class-distribution.png
- dataset-splits.png
- tensor-shape.png

## Outcome

Stage 1 successfully established a working medical imaging environment and provided a complete understanding of the PneumoniaMNIST dataset.

The dataset is now prepared for machine learning model development.

## Next Stage

Stage 2 will focus on building and training the first pneumonia detection model using PyTorch.