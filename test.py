from europeana import search_artwork

result = search_artwork("Van Gogh")

print(f"Всего найдено: {result['totalResults']} результатов\n")

items = result.get('items', [])

for item in items:
    print(f"Название: {item['title'][0]}")
    print(f"Год: {item.get('year', ['неизвестно'])[0]}")
    print(f"Музей: {item.get('dataProvider', ['неизвестно'])[0]}")
    print(f"Описание: {item.get('dcDescription', ['неизвестно'])[0]}")
    print()