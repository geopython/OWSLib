from urllib.parse import parse_qs, urlsplit

from owslib.ogcapi import API


def test_build_url_combines_path_base_and_request_parameters():
    api = API('https://example.org/api/?f=json', json_='{}')
    url = api._build_url('collections/lakes/items?limit=3', {'q': 'Lake Erie'})

    assert parse_qs(urlsplit(url).query) == {
        'limit': ['3'], 'f': ['json'], 'q': ['Lake Erie']
    }


def test_build_url_preserves_encoded_path_query():
    api = API('https://example.org/api/?f=json', json_='{}')
    url = api._build_url('collections/lakes/items?q=A%26B')

    assert url == 'https://example.org/api/collections/lakes/items?q=A%26B&f=json'
