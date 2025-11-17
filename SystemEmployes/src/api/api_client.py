from utils.common import requests

def get_indicador(indicador, fecha=None, start=None, end=None):
    api = 'https://findic.cl/api/'

    # ultimo valor
    if fecha is None and start is None:
        url = f'{api}{indicador}/last'
    
    # fecha puntual
    elif fecha:
        url = f'{api}{indicador}/date/{fecha}'
    
    # rango de fechas
    elif start and end:
        url = f'{api}{indicador}/range/{start}/{end}'
    
    response = requests.get(url)

    response.raise_for_status()
    return response.json()