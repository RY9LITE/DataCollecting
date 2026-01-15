import os
import requests
import pandas as pd
import time
from datetime import datetime, timedelta 
from typing import List, Dict
from dotenv import load_dotenv

load_dotenv()

class CurrencyDataCollector:
    
    def __init__(self):
        self.base_url = 'https://www.cbr-xml-daily.ru'
        self.session = requests.Session()
        self.setup_session()
    
    def setup_session(self):
        """Настройка HTTP сессии"""
        self.session.headers.update({
            'User-Agent': 'StudentDataCollector/1.0',
            'Accept': 'application/json',
            'Accept-Language': 'ru-RU,ru;q=0.9,en;q=0.8'
        })
    
    def get_current_rates(self, currencies=None):
        """Получение текущих курсов валют"""
        print("Запрашиваем текущие курсы валют...")
        
        url = f"{self.base_url}/daily_json.js"
        
        try:
            response = self.session.get(url, timeout=10)
            response.raise_for_status()
            data = response.json()
            
            rates = []
            date_str = data.get('Date', '')[:10]
            current_date = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            
            valute_data = data.get('Valute', {})
            
            if currencies is None:
                currencies = ['USD', 'EUR', 'GBP', 'CNY', 'JPY']
            
            for currency_code in currencies:
                if currency_code in valute_data:
                    currency_info = valute_data[currency_code]
                    
                    rates.append({
                        'дата': date_str,
                        'время_сбора': current_date,
                        'код_валюты': currency_code,
                        'название': currency_info['Name'],
                        'номинал': currency_info['Nominal'],
                        'курс_руб': currency_info['Value'],
                        'предыдущий': currency_info['Previous'],
                        'изменение': round(currency_info['Value'] - currency_info['Previous'], 4),
                        'изменение_%': round(
                            ((currency_info['Value'] - currency_info['Previous']) / 
                             currency_info['Previous']) * 100, 2
                        )
                    })
                    print(f"{currency_code}: {currency_info['Value']} ₽")
            
            print(f"\nПолучено курсов: {len(rates)}")
            return rates
            
        except Exception as e:
            print(f"Ошибка: {e}")
            return []
    
    def save_to_csv(self, data, filename):
        if not data:
            print("Нет данных для сохранения")
            return
        
        df = pd.DataFrame(data)
        
        os.makedirs(os.path.dirname(filename), exist_ok=True)
        
        df.to_csv(filename, index=False, encoding='utf-8-sig')
        
        print(f"\nДанные сохранены в: {filename}")
        print(f"Записей: {len(df)}")
        
        print("\nОбразец данных:")
        print(df.head().to_string(index=False))