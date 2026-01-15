import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from collecting_from_api.api_collector import CurrencyDataCollector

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

def main():
    print("=" * 60)
    print("СБОР КУРСОВ ВАЛЮТ ЦБ РФ")
    print("=" * 60)
    
    collector = CurrencyDataCollector()
    
    print(f"\nСобираем курсы для {len(CURRENCIES)} валют:")
    for currency in CURRENCIES:
        print(f"   • {currency}")
    
    currency_data = collector.get_current_rates(CURRENCIES)
    
    if currency_data:
        collector.save_to_csv(
            currency_data,
            'collecting_from_api/data/currency_rates.csv'
        )
    
    print("\n" + "=" * 60)
    print("ВЫПОЛНЕНО! Данные сохранены в папке collecting_from_api/data/")
    print("=" * 60)


if __name__ == "__main__":
    main()