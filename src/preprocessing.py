import pandas as pd
import numpy as np
from sqlalchemy import create_engine
import logging

logging.basicConfig(level=logging.INFO)

def preprocess_features():
    """Reads from MySQL, applies quality control, and engineers lag/weather features."""
    logging.info("Starting preprocessing and feature engineering...")
    engine = create_engine('mysql+pymysql://root:root@mysql-db:3306/nyiso_energy')
    
    df = pd.read_sql('SELECT * FROM historical_load ORDER BY timestamp', con=engine)
    df.set_index('timestamp', inplace=True)
    
    # Quality Control
    df.ffill(limit=2, inplace=True)
    
    # Temporal & Lag Features
    df['hour'] = df.index.hour
    df['dayofweek'] = df.index.dayofweek
    for lag in [24, 48, 168]:
        df[f'load_lag_{lag}h'] = df['load_mw'].shift(lag)
        
    # Weather Features (Thermal Inertia)
    df['temp_rolling_mean_6h'] = df['temperature'].rolling(window=6).mean().shift(24)
    df['cooling_degree_days'] = np.maximum(df['temperature'] - 65, 0)
    
    df.dropna(inplace=True)
    df.to_sql('processed_features', con=engine, if_exists='replace', index=True)
    logging.info("Feature engineering complete. Saved to database.")

if __name__ == "__main__":
    preprocess_features()