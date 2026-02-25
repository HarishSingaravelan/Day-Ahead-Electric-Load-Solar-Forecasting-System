import pandas as pd
import numpy as np
from sqlalchemy import create_engine
import logging

logging.basicConfig(level=logging.INFO)

def ingest_data():
    """Mocks API ingestion of NYISO grid data and inserts to MySQL."""
    logging.info("Ingesting raw grid and weather data...")
    engine = create_engine('mysql+pymysql://root:root@mysql-db:3306/nyiso_energy')
    
    # Simulating data pull
    dates = pd.date_range(start="2024-01-01", end="2024-01-31", freq="h")[:-1]
    df = pd.DataFrame({
        'timestamp': dates,
        'load_mw': np.random.normal(5000, 500, len(dates)),
        'temperature': np.random.normal(60, 15, len(dates)),
        'solar_ghi': np.maximum(np.sin(np.arange(len(dates)) * (2 * np.pi / 24)) * 1000, 0)
    })
    
    df.to_sql('historical_load', con=engine, if_exists='replace', index=False)
    logging.info("Data successfully loaded into MySQL.")

if __name__ == "__main__":
    ingest_data()