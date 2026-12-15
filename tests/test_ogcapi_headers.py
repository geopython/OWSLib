from owslib.ogcapi import REQUEST_HEADERS
from owslib.ogcapi.features import Features
from owslib.ogcapi.records import Records


def test_headers_are_not_shared_between_clients():
    default_headers = dict(REQUEST_HEADERS)

    features = Features('https://a.example.org', json_='{}',
                        headers={'Authorization': 'Bearer a'})
    records = Records('https://b.example.org', json_='{}')

    assert features.headers['Authorization'] == 'Bearer a'
    assert 'Authorization' not in records.headers
    assert REQUEST_HEADERS == default_headers
