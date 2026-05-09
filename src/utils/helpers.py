def load_data(file_path):
    """Load data from a specified file path."""
    import pandas as pd
    return pd.read_csv(file_path)

def save_data(data, file_path):
    """Save data to a specified file path."""
    import pandas as pd
    data.to_csv(file_path, index=False)

def split_data(data, target_column):
    """Split the data into features and target."""
    X = data.drop(columns=[target_column])
    y = data[target_column]
    return X, y

def encode_categorical_features(data):
    """Encode categorical features using one-hot encoding."""
    return pd.get_dummies(data, drop_first=True)

def normalize_data(data):
    """Normalize numerical features in the dataset."""
    from sklearn.preprocessing import StandardScaler
    scaler = StandardScaler()
    return pd.DataFrame(scaler.fit_transform(data), columns=data.columns)