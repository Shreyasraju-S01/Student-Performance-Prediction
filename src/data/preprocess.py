def load_data(file_path):
    # Function to load data from a specified file path
    import pandas as pd
    data = pd.read_csv(file_path)
    return data

def clean_data(data):
    # Function to clean the dataset
    # Example cleaning steps:
    # - Handle missing values
    # - Remove duplicates
    # - Convert data types if necessary
    data = data.dropna()  # Example: drop rows with missing values
    data = data.drop_duplicates()  # Example: remove duplicate rows
    return data

def transform_features(data):
    # Function to transform features for modeling
    # Example transformations:
    # - Encoding categorical variables
    # - Normalizing or scaling numerical features
    data = pd.get_dummies(data)  # Example: one-hot encoding for categorical variables
    return data

def preprocess_data(file_path):
    # Main function to preprocess the data
    raw_data = load_data(file_path)
    cleaned_data = clean_data(raw_data)
    processed_data = transform_features(cleaned_data)
    return processed_data