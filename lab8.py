import requests
import random

# генеруємо випадковий ID від 1 до 100
user_id = random.randint(1, 100)

url = f"https://anapioficeandfire.com/api/characters/{user_id}"

try:
    response = requests.get(url)
    data = response.json()

    print("ID:", user_id)
    print("Ім'я:", data["name"])
    print("Стать:", data["gender"])
    print("Культура:", data["culture"])

except:
    print("Сталася помилка при отриманні даних.")