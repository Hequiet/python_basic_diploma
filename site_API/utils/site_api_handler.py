import requests
import json
from settings import SiteSettings

site_api = SiteSettings()

url = site_api.url_site

city = None
api_key = site_api.api_key.get_secret_value()


def _make_response(city: str = city, url: str = url, app: str = api_key, lim: int = 1, success: int = 200) -> str:
    """
    Функция для выполнения запроса, проверки успешности и получения данных.
    Функция получает на вход название города, переводит его в координаты ширины и долготы и по этим данным
    получает температуру и скорость ветра в этом городе
    :param city: город
    :type: str
    :param url: ссылка
    :type: str
    :param app: ключ API
    :type: str
    :param lim: кол-во локаций в запросе API
    :type: int
    :param success: успешность запроса
    :type: int
    :return: строка с данными
    :rtype: str
    """
    city_coordinates = requests.get(f'{url}?q={city}&limit={lim}&appid={app}')

    status_code = city_coordinates.status_code
    if status_code == success:
        data = json.loads(city_coordinates.text)
        latg = data[0]['lat']
        long = data[0]['lon']
        city_weather = requests.get(
            'https://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid=133c8a2df1599c47517254c9dc988748&units=metric&lang=ru'.format(
                lat=latg, lon=long))
        data2 = json.loads(city_weather.text)
        result = '{name} - {weather}. Температура: {temp} C. Скорость ветра: {wind} м/с'.format(name=data2['name'],
                                                                                                weather=
                                                                                                data2['weather'][0][
                                                                                                    'main'],
                                                                                                temp=str(round(
                                                                                                    data2['main'][
                                                                                                        'temp'], 2)),
                                                                                                wind=data2['wind'][
                                                                                                    'speed'])
        print(result)
        return result
    return status_code


if __name__ == '__main__':
    _make_response()
