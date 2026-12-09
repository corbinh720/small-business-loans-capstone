from datetime import timedelta
from pathlib import Path
from unittest.mock import MagicMock, patch

import requests
from streamlit.testing.v1 import AppTest

from src.backend.cloud import upload, signed_url


DASHBOARD = str(
    Path(__file__).resolve().parents[1]
    / 'src/frontend/dashboard.py'
)


def test_cloud_upload(monkeypatch):
    monkeypatch.setenv('GCS_BUCKET', 'test-bucket')

    with patch('google.cloud.storage.Client') as client:
        bucket = client.return_value.bucket.return_value
        blob = bucket.blob.return_value
        blob.name = 'processed/tracts.csv'

        result = upload('data/tracts.csv')

        assert result == 'processed/tracts.csv'
        client.return_value.bucket.assert_called_once_with(
            'test-bucket'
        )
        bucket.blob.assert_called_once_with(
            'processed/tracts.csv'
        )
        blob.upload_from_filename.assert_called_once_with(
            'data/tracts.csv',
            content_type='text/csv'
        )


def test_signed_url(monkeypatch):
    monkeypatch.setenv('GCS_BUCKET', 'test-bucket')

    with patch('google.cloud.storage.Client') as client:
        bucket = client.return_value.bucket.return_value
        blob = bucket.blob.return_value
        blob.generate_signed_url.return_value = (
            'https://example.com/test.csv'
        )

        assert signed_url() == 'https://example.com/test.csv'
        blob.generate_signed_url.assert_called_once_with(
            version='v4',
            expiration=timedelta(minutes=10),
            method='GET'
        )


def sample_records():
    return [
        {
            'tract_id': '13063040308',
            'county': 'Clayton',
            'loan_score': 62,
            'inclusive_growth_score': 40,
            'business_growth': 10.0
        },
        {
            'tract_id': '13089023433',
            'county': 'DeKalb',
            'loan_score': 65,
            'inclusive_growth_score': 55,
            'business_growth': 15.0
        }
    ]


def test_dashboard():
    response = MagicMock()
    response.json.return_value = sample_records()

    with patch('requests.get', return_value=response):
        app = AppTest.from_file(DASHBOARD).run()

        assert not app.exception
        assert len(app.metric) == 3
        assert app.metric[0].value == '2'

        app.multiselect[0].set_value(['Clayton']).run()
        assert not app.exception
        assert app.metric[0].value == '1'

        app.text_input[0].set_value('not-found').run()
        assert not app.exception
        assert app.info[0].value == 'No matching records.'


def test_dashboard_empty():
    response = MagicMock()
    response.json.return_value = []

    with patch('requests.get', return_value=response):
        app = AppTest.from_file(DASHBOARD).run()

        assert not app.exception
        assert app.info[0].value == 'No records available.'


def test_dashboard_api_error():
    with patch(
        'requests.get',
        side_effect=requests.ConnectionError
    ):
        app = AppTest.from_file(DASHBOARD).run()

        assert not app.exception
        assert 'API unavailable' in app.error[0].value
