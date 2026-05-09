def create_features(data):
    # Example feature creation: adding a new feature based on existing ones
    data['new_feature'] = data['feature1'] * data['feature2']
    return data

def encode_categorical_features(data):
    # Example encoding of categorical features
    data = pd.get_dummies(data, columns=['categorical_feature1', 'categorical_feature2'], drop_first=True)
    return data

def build_features(data):
    # Main function to build features
    data = create_features(data)
    data = encode_categorical_features(data)
    return data

# Example usage
if __name__ == "__main__":
    import pandas as pd

    # Load your data here
    # data = pd.read_csv('path_to_your_data.csv')
    # processed_data = build_features(data)
    # print(processed_data.head())