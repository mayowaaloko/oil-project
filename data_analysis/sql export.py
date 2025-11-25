import pandas as pd
from sqlalchemy import create_engine
from dotenv import load_dotenv
import os
from psycopg2 import connect
from psycopg2.extensions import ISOLATION_LEVEL_AUTOCOMMIT




df_monthly_prod = pd.read_csv("../analysis/data/eda_monthly_production.csv")
df_sales = pd.read_csv("../analysis/data/production_sales_features.csv")
df_geographic = pd.read_csv("../analysis/data/eda_geographic_summary.csv")
df_forecast_monthly = pd.read_csv("../data_analysis/forecasting/production_forecast_2025_2026.csv")
df_forecast_annual = pd.read_csv("../data_analysis/forecasting/annual_forecast_summary.csv")

df_elasticity_summary = pd.read_csv("../data_analysis/elasticity/elasticity_summary.csv")
df_elasticity_regional = pd.read_csv("../data_analysis/elasticity/regional_elasticity.csv")
df_scenario_forecast = pd.read_csv("../data_analysis/scenarios/scenario_production_forecast.csv")
df_cluster_assignments = pd.read_csv("../data_analysis/clustering/state_cluster_assignments.csv")
df_cluster_strategies = pd.read_csv("../data_analysis/clustering/cluster_business_strategies.csv")

# ----------------------------
# Load Environment Variables
# ----------------------------
load_dotenv()

DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_NAME = os.getenv("DB_NAME")

# CREATE DATABASE IF NOT EXISTS
# -----------------------
def create_database():
    try:
        conn = connect(
            dbname="postgres",   # connect to default postgres db
            user=DB_USER,
            password=DB_PASSWORD,
            host=DB_HOST,
            port=DB_PORT
        )
        conn.set_isolation_level(ISOLATION_LEVEL_AUTOCOMMIT)

        cur = conn.cursor()

        # check if DB exists
        cur.execute(f"SELECT 1 FROM pg_database WHERE datname = '{DB_NAME}';")
        exists = cur.fetchone()

        if not exists:
            cur.execute(f"CREATE DATABASE {DB_NAME};")
            print(f"✅ Database '{DB_NAME}' created successfully.")
        else:
            print(f"ℹ️ Database '{DB_NAME}' already exists.")

        cur.close()
        conn.close()

    except Exception as e:
        print(f"❌ Error creating database: {e}")

# Run DB creation
create_database()
# ----------------------------
# Build PostgreSQL Connection
# ----------------------------
connection_url = f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
engine = create_engine(connection_url)

# ----------------------------
# Export Tables to Database
# ----------------------------
def export_to_sql(df, table_name):
    try:
        df.to_sql(table_name, engine, if_exists='replace', index=False)
        print(f"✔ Successfully exported: {table_name}")
    except Exception as e:
        print(f"❌ Failed exporting {table_name}: {e}")

# ----------------------------
# Priority 1 (Must-Have)
# ----------------------------
export_to_sql(df_monthly_prod, "eda_monthly_production")
export_to_sql(df_sales, "production_sales_features")
export_to_sql(df_geographic, "eda_geographic_summary")
export_to_sql(df_forecast_monthly, "production_forecast_2025_2026")
export_to_sql(df_forecast_annual, "annual_forecast_summary")

# ----------------------------
# Priority 2 (Analysis Depth)
# ----------------------------
export_to_sql(df_elasticity_summary, "elasticity_summary")
export_to_sql(df_elasticity_regional, "regional_elasticity")
export_to_sql(df_scenario_forecast, "scenario_production_forecast")
export_to_sql(df_cluster_assignments, "state_cluster_assignments")
export_to_sql(df_cluster_strategies, "cluster_business_strategies")

print("\n⭐ All exports completed.")
