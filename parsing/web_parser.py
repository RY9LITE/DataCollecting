import requests
from bs4 import BeautifulSoup
import pandas as pd
import time
import os

class GitHubTrendingParser:
    
    def __init__(self):
        self.base_url = "https://github.com/trending"
    
    def parse_trending(self, language="python"):
        url = f"{self.base_url}/{language}" if language else self.base_url
        
        print(f"Парсим GitHub Trending ({language if language else 'all'})...")
        
        try:
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
            }
            
            response = requests.get(url, headers=headers, timeout=10)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.text, 'html.parser')
            repos = []
            
            articles = soup.find_all('article', class_='Box-row')
            
            for article in articles[:10]: 
                try:
                    title_elem = article.find('h2', class_='h3')
                    if title_elem:
                        link_elem = title_elem.find('a')
                        if link_elem:
                            repo_link = link_elem.get('href', '')
                            repo_full_name = repo_link.strip('/')
                            
                            if '/' in repo_full_name:
                                author, repo_name = repo_full_name.split('/', 1)
                            else:
                                author = repo_full_name
                                repo_name = repo_full_name
                            
                            desc_elem = article.find('p', class_='col-9')
                            description = desc_elem.text.strip() if desc_elem else "Нет описания"
                            
                            stars_elem = article.find('a', href=lambda x: x and 'stargazers' in x)
                            stars = stars_elem.text.strip() if stars_elem else "0"
                            
                            forks_elem = article.find('a', href=lambda x: x and 'forks' in x)
                            forks = forks_elem.text.strip() if forks_elem else "0"
                            
                            lang_elem = article.find('span', itemprop='programmingLanguage')
                            language = lang_elem.text.strip() if lang_elem else "Не указан"
                            
                            repos.append({
                                'автор': author,
                                'репозиторий': repo_name,
                                'описание': description[:200] + '...' if len(description) > 200 else description,
                                'звезды': stars.replace(',', ''),
                                'форки': forks.replace(',', ''),
                                'язык': language,
                                'ссылка': f"https://github.com{repo_link}",
                                'время_парсинга': time.strftime('%Y-%m-%d %H:%M:%S')
                            })
                            
                except Exception as e:
                    continue
            
            print(f"Найдено репозиториев: {len(repos)}")
            return repos
            
        except Exception as e:
            print(f"Ошибка при парсинге: {e}")
            return []
    
    def save_to_csv(self, data, filename):
        """Сохранение данных в CSV"""
        if not data:
            print("Нет данных для сохранения")
            return
        
        df = pd.DataFrame(data)
        
        os.makedirs(os.path.dirname(filename), exist_ok=True)
        
        df.to_csv(filename, index=False, encoding='utf-8-sig')
        print(f"Данные сохранены в: {filename}")
        print(f"Записей: {len(df)}")
        
        print("\nПервые 3 записи:")
        print(df.head(3).to_string(index=False))