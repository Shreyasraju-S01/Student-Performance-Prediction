from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error
import pandas as pd

class StudentPerformanceModel:
    def __init__(self):
        self.model = LinearRegression()

    def train(self, X, y):
        self.model.fit(X, y)

    def predict(self, X):
        return self.model.predict(X)

    def evaluate(self, X, y):
        predictions = self.predict(X)
        mse = mean_squared_error(y, predictions)
        return mse

def load_data(file_path):
    data = pd.read_csv(file_path)
    return data

def preprocess_data(data):
    # Implement preprocessing steps here
    return data

def main():
    # Example usage
    data = load_data('path/to/data.csv')
    processed_data = preprocess_data(data)
    
    X = processed_data.drop('target_column', axis=1)
    y = processed_data['target_column']
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    model = StudentPerformanceModel()
    model.train(X_train, y_train)
    
    mse = model.evaluate(X_test, y_test)
    print(f'Mean Squared Error: {mse}')

if __name__ == "__main__":
    main()