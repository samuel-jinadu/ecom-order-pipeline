%pip install kagglehub

import os
import shutil
import kagglehub

# Use the single KAGGLE_API_TOKEN variable instead of username + key
os.environ["KAGGLE_API_TOKEN"] = dbutils.secrets.get(scope="kaggle_creds", key="api_token")

# Download and copy to your Unity Catalog Volume
local_path = kagglehub.dataset_download("olistbr/brazilian-ecommerce")
volume_path = "/Volumes/workspace/default/ecom_raw_files"
spark.sql("CREATE VOLUME IF NOT EXISTS workspace.default.ecom_raw_files")
os.makedirs(volume_path, exist_ok=True)

for file_name in os.listdir(local_path):
    shutil.copy(os.path.join(local_path, file_name), volume_path)

print("Loaded files:", os.listdir(volume_path))