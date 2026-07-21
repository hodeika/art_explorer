from mistralai.client import Mistral
from dotenv import load_dotenv
import os

load_dotenv()

MISTRAL_API_KEY = os.getenv("MISTRAL_API_KEY")

def analyze_artworks(items):
    if not items:
        return "Нет работ на выбранную тему"

    artworks_text = ""
    for i, art in enumerate(items, 1):
        title = art.get("title", ["неизвестно"])[0]
        year = art.get("year", ["неизвестно"])[0]
        data = art.get("dataProvider", ["неизвестно"])[0]
        description = art.get("dcDescription", ["неизвестно"])[0]
        artworks_text += f"{i}. {title} ({year})\n   Музей: {data}\n   {description}\n\n"

    prompt = f"""Ты — известный искусствовед и куратор европейских музеев. 
Тебе предоставлен список произведений искусства из коллекций разных музеев Европы. 
Проанализируй их и напиши рассказ на русском языке в 200-250 слов.

Расскажи:
- В каком историческом и культурном контексте создавались эти работы
- Что объединяет эти произведения по стилю, технике или теме
- Интересные факты про автора или эпоху
- Названия произведений оставляй на оригинальном языке, не переводи их (при наличии официального названия на русском языке, в скобках рядом прописывай его)

Говори живо и увлечённо — как будто ведёшь экскурсию для людей которые впервые знакомятся с этим искусством.

Произведения:
{artworks_text}"""

    client = Mistral(api_key=MISTRAL_API_KEY)
    response = client.chat.complete(
        model="mistral-small-latest",
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content.strip()