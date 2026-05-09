#!/bin/bash

# Activate the virtual environment
source ../venv/bin/activate

# Run the training script
python ../src/models/train.py

# Deactivate the virtual environment
deactivate