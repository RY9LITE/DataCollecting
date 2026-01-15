API_CONFIG = {
    'cbr': {
        'base_url': 'https://www.cbr-xml-daily.ru',
        'endpoints': {
            'daily': '/daily_json.js',
            'archive': '/archive/{YEAR}/{MONTH}/{DAY}/daily_json.js'
        }
    }
}

CURRENCIES = [
    'USD',  
    'EUR',  
    'GBP',  
    'CNY', 
    'JPY',  
    'CHF',  
    'TRY',  
    'KZT',  
    'UAH',  
    'BYN'   
]

CITIES = [
    'Moscow',
    'Saint Petersburg',
    'Kazan',
    'London',
    'Paris'
]