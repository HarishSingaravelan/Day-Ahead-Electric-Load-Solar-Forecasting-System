import pandas as pd
import lightgbm as lgb
from sqlalchemy import create_engine
import joblib
import logging

logging.basicConfig(level=logging.INFO)

def train_models():
    """Trains deterministic and probabilistic models, saving them as artifacts."""
    logging.info("Training LightGBM models...")
    engine = create_engine('mysql+pymysql://root:root@mysql-db:3306/nyiso_energy')
    df = pd.read_sql('SELECT * FROM processed_features', con=engine).set_index('timestamp')
    
    X = df.drop(columns=['load_mw'])
    y = df['load_mw']
    
    train_data = lgb.Dataset(X, label=y)
    
    # Train Deterministic Model
    model_mean = lgb.train({'objective': 'regression'}, train_data, num_boost_round=100)
    joblib.dump(model_mean, '/opt/airflow/models/lgb_mean.pkl')
    
    # Train Probabilistic Models
    model_p10 = lgb.train({'objective': 'quantile', 'alpha': 0.10}, train_data, num_boost_round=100)
    model_p90 = lgb.train({'objective': 'quantile', 'alpha': 0.90}, train_data, num_boost_round=100)
    
    joblib.dump(model_p10, '/opt/airflow/models/lgb_p10.pkl')
    joblib.dump(model_p90, '/opt/airflow/models/lgb_p90.pkl')
    logging.info("Models trained and saved to /models directory.")

if __name__ == "__main__":
    train_models()