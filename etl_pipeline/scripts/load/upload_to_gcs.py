from google.cloud import storage

def upload_to_gcs(file_path):
    bucket_name = "my-gcs-bucket"
    destination_blob_name = "raw/api_data.json"

    client = storage.Client()
    bucket = client.bucket(bucket_name)
    blob = bucket.blob(destination_blob_name)
    blob.upload_from_filename(file_path)

    return f"gs://{bucket_name}/{destination_blob_name}"