import requests
from typing import NamedTuple, Optional

class CountryResult(NamedTuple):
    found: bool
    name: Optional[str] = None
    capital: Optional[str] = None
    error: Optional[str] = None

def get_country_info(country_code):
    """ Returns a CountryResult NamedTuple with country info or error details.
    If country is found, returns CountryResult(found=True, name=..., capital=...)
    If country is not found, returns CountryResult(found=False)
    If there is an error connecting to the API, returns CountryResult(found=False, error=...)"""

    try:
        url = create_url(country_code)
        json_response = make_api_request(url)
        if not json_response:
             return CountryResult(found=False)
        name = get_name_from_response(json_response)
        capital = get_capital_from_response(json_response)
        return CountryResult(found=True, name=name, capital=capital)
    except Exception as e:
        return CountryResult(found=False, error='Error connecting to API')

def create_url(country_code):
    url = f'https://restcountries.com/v3.1/alpha/{country_code}'
    return url


def make_api_request(url):
    response = requests.get(url)
    if response.status_code == 404:
        return None
    response.raise_for_status()
    json = response.json()  
    return json


def get_name_from_response(json_response):
    name = json_response[0]['name']['official']
    return name


def get_capital_from_response(json_response):
    capitals = json_response[0].get('capital', [])
    if capitals:
        return capitals[0]
    return 'Not available'
