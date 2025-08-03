#  from scripts.extract.fetch_api_data import fetch_api_data
# from scripts.load.upload_to_gcs import upload_to_gcs
# from scripts.load.load_to_bq import load_to_bigquery

# if __name__ == "__main__":
    # file_path = fetch_api_data()
    # gcs_uri = upload_to_gcs(file_path)
    # load_to_bigquery(gcs_uri) 

import os
from dotenv import load_dotenv

from scripts.extract.fetch_api_data import fetch_api_data
from scripts.load.upload_to_gcs import upload_to_gcs
from scripts.load.load_to_bq import load_to_bigquery
from utils.logger import get_logger

# Load .env variables
load_dotenv()

# Initialize logger
logger = get_logger()

def main():
    try:
        logger.info("📥 Starting ETL pipeline")

        # 1. Extract: Fetch data from API
        local_file_path = fetch_api_data()
        logger.info(f"✅ Data fetched and saved to: {local_file_path}")

        # 2. Load to GCS
        gcs_uri = upload_to_gcs(local_file_path)
        logger.info(f"☁️ Data uploaded to GCS: {gcs_uri}")

        # 3. Load to BigQuery
        load_to_bigquery(gcs_uri)
        logger.info("🎯 Data loaded into BigQuery successfully.")

        logger.info("🏁 ETL pipeline completed.")

    except Exception as e:
        logger.error(f"❌ ETL pipeline failed: {e}")
        raise

if __name__ == "__main__":
    main()
