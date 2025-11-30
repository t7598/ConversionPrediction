import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Load data
train = pd.read_csv('../data/raw/train.csv')
test = pd.read_csv('../data/raw/test.csv')

# Basic info
print(f"Train shape: {train.shape}")
print(f"Test shape: {test.shape}")
print("\nColumn names:")
print(train.columns.tolist())
print("\nData types:")
print(train.dtypes)
print("\nFirst few rows:")
print(train.head())