def load_data(file_path):
    """
    Load dataset from the specified file path.

    Parameters:
    file_path (str): The path to the dataset file.

    Returns:
    DataFrame: A pandas DataFrame containing the loaded data.
    """
    import pandas as pd

    try:
        data = pd.read_csv(file_path)
        return data
    except Exception as e:
        print(f"Error loading data: {e}")
        return None

def load_raw_data():
    """
    Load raw data from the raw data directory.

    Returns:
    DataFrame: A pandas DataFrame containing the raw data.
    """
    import os

    raw_data_dir = os.path.join(os.path.dirname(__file__), '..', 'data', 'raw')
    # Assuming the raw data is in CSV format and named 'raw_data.csv'
    file_path = os.path.join(raw_data_dir, 'raw_data.csv')
    return load_data(file_path)

def load_processed_data():
    """
    Load processed data from the processed data directory.

    Returns:
    DataFrame: A pandas DataFrame containing the processed data.
    """
    import os

    processed_data_dir = os.path.join(os.path.dirname(__file__), '..', 'data', 'processed')
    # Assuming the processed data is in CSV format and named 'processed_data.csv'
    file_path = os.path.join(processed_data_dir, 'processed_data.csv')
    return load_data(file_path)