# ⚡ Day-Ahead Electric Load & Solar Forecasting System

## 📊 Project Overview

This repository contains an end-to-end, production-grade machine learning pipeline designed to forecast day-ahead electric demand and solar generation. Built to tackle the short-term forecasting challenges faced by modern power grids and Independent System Operators (ISOs), this system ingests meteorological data, executes automated data quality control, and generates deterministic (mean) and probabilistic (P10/P90) load forecasts to support grid reliability and energy market operations.

## 🏗️ Architecture & Tech Stack

* **Orchestration:** Apache Airflow (Automated daily batch execution)
* **Data Storage:** MySQL (Historical load, weather data, and forecast archiving)
* **Modeling:** LightGBM (Gradient Boosting with Quantile Regression for probabilistic bounds)
* **Feature Engineering:** Pandas, Scikit-learn (Temporal lags, thermal inertia calculations)
* **Deployment:** Docker & Docker Compose
* **Visualization:** Tableau (Interactive dashboard for operations stakeholders)

## ⚙️ Methodology

1. **Data Quality Control:** Automated handling of sensor dropouts and missing grid data using rolling median imputation to ensure continuous time-series indexing.

2. **Feature Engineering:** Construction of autoregressive lag features (strict 24h+ shifts to prevent data leakage) and complex meteorological features (e.g., 6-hour rolling temperature means to capture building thermal inertia).

3. **Probabilistic Forecasting:** Instead of a single point-estimate, the model utilizes LightGBM's quantile regression objective to output 10th and 90th percentile confidence intervals, providing a probabilistic assessment of extreme weather impacts on grid capacity.

## 🚀 How to Run Locally

This project is fully containerized. Follow these steps to spin up the database, orchestration tool, and machine learning environment on your local machine.

### 1. Prerequisites

Ensure you have the following installed:
* Docker Desktop (Running in the background)
* Git

### 2. Clone the Repository

```bash
git clone https://github.com/YourUsername/Day-Ahead-Load-Forecasting.git
cd Day-Ahead-Load-Forecasting
```

### 3. Spin Up the Infrastructure

Start the MySQL database and Apache Airflow environments. (Note: MySQL is mapped to port `3307` locally to avoid conflicts with standard local MySQL installations).

```bash
docker-compose up -d
```

Wait about 45–60 seconds for the containers to fully initialize and build the internal Airflow database.

### 4. Install Machine Learning System Dependencies

LightGBM requires a specific C++ OpenMP package to run optimally. Install it directly into the running Airflow container as the root user by running this command from the project folder:

```bash
docker-compose exec -u root airflow-webserver bash -c "apt-get update && apt-get install -y libgomp1"
```

### 5. Retrieve the Airflow Login Password

This environment uses Airflow's standalone mode, which automatically generates a secure admin password on startup. Retrieve it by running:

```bash
docker-compose exec airflow-webserver cat standalone_admin_password.txt
```

Copy the password outputted to your terminal.

### 6. Execute the Forecasting Pipeline

1. Open your web browser and navigate to `http://localhost:8080`.
2. Log in using:
   * **Username:** `admin`
   * **Password:** (Paste the password you retrieved in Step 5)
3. In the Airflow UI, locate the DAG named `energy_day_ahead_forecast`. (Note: The internal DAG ID reflects the regional grid data structure used).
4. Unpause the DAG (click the toggle on the left) and click the "Trigger DAG" (▶) button on the right to start the pipeline.
5. Click on the DAG name and navigate to the Graph or Grid view to watch the tasks (`ingest_data` ➔ `preprocess_features` ➔ `train_model` ➔ `generate_forecast`) execute sequentially.

### 7. View the Output

Once the Airflow DAG completes successfully, the final deterministic and probabilistic forecasts are written to the MySQL database.

You can connect your preferred database client (or Tableau) to view the output:

* **Host:** `127.0.0.1`
* **Port:** `3307`
* **Username:** `root`
* **Password:** `root`
* **Database:** `energy`
* **Table:** `forecast_output`

## 📈 Expected Results

The system generates three forecast outputs for each hour of the next day:
* **Mean Forecast** - Deterministic point estimate
* **P10 Forecast** - 10th percentile (lower bound for grid reserve planning)
* **P90 Forecast** - 90th percentile (upper bound for capacity planning)

## 🛑 Shutting Down

To stop all containers and free up system resources:

```bash
docker-compose down
```

To completely remove all data volumes (database contents):

```bash
docker-compose down -v
```

## 📝 Project Structure

```
Day-Ahead-Load-Forecasting/
├── dags/                      # Airflow DAG definitions
│   └── forecast_dag.py
├── scripts/                   # ML pipeline scripts
│   ├── ingest.py
│   ├── preprocess.py
│   ├── train.py
│   └── forecast.py
├── docker-compose.yml         # Container orchestration
├── Dockerfile                 # Custom Airflow image
└── README.md
```

## 🔧 Troubleshooting

**Issue:** Airflow UI not loading
* **Solution:** Wait an additional 30 seconds for initialization, then refresh the browser

**Issue:** LightGBM import errors
* **Solution:** Ensure Step 4 (libgomp1 installation) was completed successfully

**Issue:** MySQL connection refused
* **Solution:** Verify Docker containers are running with `docker-compose ps`

## 📚 Additional Resources

* [Apache Airflow Documentation](https://airflow.apache.org/docs/)
* [LightGBM Documentation](https://lightgbm.readthedocs.io/)

## 📄 License

This project is licensed under the MIT License.

## 👥 Contributing

Contributions are welcome! Please open an issue or submit a pull request.