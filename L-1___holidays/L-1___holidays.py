import os
import requests
from dotenv import load_dotenv


MONTHS = {
    1: "Января",
    2: "Февраля",
    3: "Марта",
    4: "Апреля",
    5: "Мая",
    6: "Июня",
    7: "Июля",
    8: "Августа",
    9: "Сентября",
    10: "Октября",
    11: "Ноября",
    12: "Декабря",
}

def get_holidays_inf(token):
    payload = {
    "api_key" : token,
    "year" : "2025",
    "country" : "RU"
}
    url = 'https://calendarific.com/api/v2/holidays'
    response = requests.get(url, params=payload)
    response.raise_for_status()
    for holiday_data in response.json()["response"]["holidays"]:
        datetime_info = holiday_data["date"]["datetime"]
        print(f'Дата: {datetime_info["day"]} {MONTHS.get(datetime_info["month"])}\nНазвание праздника: {holiday_data["name"]}\nОписание: {holiday_data["description"]}')


def main():
    load_dotenv()
    token = os.getenv("TOKEN")
    get_holidays_inf(token)


if __name__ == "__main__":

    main()
