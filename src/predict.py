import pandas as pd
from sqlalchemy import create_engine
import joblib
import logging

logging.basicConfig(level=logging.INFO)

def generate_forecast():
    """Loads models, predicts next 24 hours, and writes to MySQL output table."""
    logging.info("Generating day-ahead forecast...")
    engine = create_engine('mysql+pymysql://root:root@mysql-db:3306/nyiso_energy')
    
    # Simulating loading tomorrow's weather forecast features
    df = pd.read_sql('SELECT * FROM processed_features ORDER BY timestamp DESC LIMIT 24', con=engine)
    X_pred = df.drop(columns=['load_mw', 'timestamp'], errors='ignore')
    
    model_mean = joblib.load('/opt/airflow/models/lgb_mean.pkl')
    model_p10 = joblib.load('/opt/airflow/models/lgb_p10.pkl')
    model_p90 = joblib.load('/opt/airflow/models/lgb_p90.pkl')
    
    predictions = pd.DataFrame({
        'forecast_time': df['timestamp'] + pd.Timedelta(days=1),
        'predicted_load_mw': model_mean.predict(X_pred),
        'p10_bound': model_p10.predict(X_pred),
        'p90_bound': model_p90.predict(X_pred)
    })
    
    predictions.to_sql('forecast_output', con=engine, if_exists='append', index=False)
    logging.info("Forecast successfully written to MySQL.")

if __name__ == "__main__":
    generate_forecast()