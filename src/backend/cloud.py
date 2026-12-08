"""Private GCS upload and short-lived signed retrieval (CLI only)."""
import argparse
import os
from datetime import timedelta
from pathlib import Path


def upload(path):
    from google.cloud import storage
    client = storage.Client()
    bucket = client.bucket(os.environ['GCS_BUCKET'])
    blob = bucket.blob('processed/tracts.csv')
    blob.upload_from_filename(str(path), content_type='text/csv')
    return blob.name


def signed_url():
    from google.cloud import storage
    client = storage.Client()
    blob = client.bucket(os.environ['GCS_BUCKET']).blob('processed/tracts.csv')
    return blob.generate_signed_url(version='v4',
                                    expiration=timedelta(minutes=10),
                                    method='GET')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('action', choices=['upload', 'url'])
    args = parser.parse_args()
    print(upload(Path('data/tracts.csv')) if args.action == 'upload'
          else signed_url())
