import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from parsing.web_parser import GitHubTrendingParser

def main():
    print("=" * 60)
    print("ПАРСИНГ: GitHub Trending")
    print("=" * 60)
    
    parser = GitHubTrendingParser()
    
    print("\nСобираем трендовые репозитории на Python...")
    repos_data = parser.parse_trending(language="python")
    
    if repos_data:
        parser.save_to_csv(
            repos_data,
            'parsing/data/github_trending.csv'
        )
    else:
        print("Не удалось получить данные")
        import pandas as pd
        test_data = [
            {'автор': 'torvalds', 'репозиторий': 'linux', 'звезды': '150000'},
            {'автор': 'microsoft', 'репозиторий': 'vscode', 'звезды': '145000'},
            {'автор': 'facebook', 'репозиторий': 'react', 'звезды': '210000'}
        ]
        df = pd.DataFrame(test_data)
        os.makedirs('parsing/data', exist_ok=True)
        df.to_csv('parsing/data/github_trending.csv', index=False, encoding='utf-8')
        print("Созданы тестовые данные")
    
    print("\n" + "=" * 60)
    print("ВЫПОЛНЕНО!")
    print("=" * 60)

if __name__ == "__main__":
    main()