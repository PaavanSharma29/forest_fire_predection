import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import pickle
import os

def create_model():
    print("Generating synthetic data for Forest Fire Prediction...")
    # Features: [Temperature (°C), Humidity (%), Wind Speed (km/h), Rainfall (mm)]
    np.random.seed(42)
    
    # Generate ~1000 samples
    n_samples = 1000
    temperature = np.random.uniform(15, 45, n_samples)
    humidity = np.random.uniform(10, 90, n_samples)
    wind_speed = np.random.uniform(0, 30, n_samples)
    rainfall = np.random.uniform(0, 50, n_samples)
    
    # Create a basic rule for 'fire' likelihood to make the dataset realistic
    # High temp, low humidity, high wind, low rain increase the probability of fire.
    fire_prob = (
        (temperature - 15) / 30 * 0.4 + 
        (90 - humidity) / 80 * 0.3 + 
        (wind_speed) / 30 * 0.2 - 
        (rainfall) / 50 * 0.3
    )
    
    # Normalize probabilities somewhat and assign classes
    fire_occurrence = np.where(fire_prob + np.random.normal(0, 0.1, n_samples) > 0.5, 1, 0)
    
    # Create DataFrame
    data = pd.DataFrame({
        'Temperature': temperature,
        'Humidity': humidity,
        'Wind_Speed': wind_speed,
        'Rainfall': rainfall,
        'Fire': fire_occurrence
    })
    
    X = data[['Temperature', 'Humidity', 'Wind_Speed', 'Rainfall']]
    y = data['Fire']
    
    print("Training Random Forest model...")
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)
    
    score = model.score(X_test, y_test)
    print(f"Model trained successfully. Accuracy on test set: {score:.2f}")
    
    # Save the model
    model_path = os.path.join(os.path.dirname(__file__), 'model.pkl')
    with open(model_path, 'wb') as f:
        pickle.dump(model, f)
        
    print(f"Model saved to {model_path}")

if __name__ == '__main__':
    create_model()
