import requests
import json

url = 'http://api.openweathermap.org/geo/1.0/direct'

city = None
key = '133c8a2df1599c47517254c9dc988748'


def _make_response(city=city, url=url, app=key, lim=1, success=200):
    response = requests.get(f'{url}?q={city}&limit={lim}&appid={app}')

    status_code = response.status_code
    if status_code == success:
        data = json.loads(response.text)
        latg = data[0]['lat']
        long = data[0]['lon']
        my_req2 = requests.get(
            'https://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid=133c8a2df1599c47517254c9dc988748&lang=ru'.format(
                lat=latg, lon=long))
        data2 = json.loads(my_req2.text)
        result = data2['name'], '-', data2['weather'][0]['main']
        print(result)
        return ' '.join(result)
    return status_code


# _make_response(url, city, key)






""" 
my_req = requests.get('http://api.openweathermap.org/geo/1.0/direct?q={0}&limit=1&appid=133c8a2df1599c47517254c9dc988748'
                      .format(city))
data = json.loads(my_req.text)
# print(data[0]['name'])


latg = data[0]['lat']
long = data[0]['lon']
my_req2 = requests.get('https://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid=133c8a2df1599c47517254c9dc988748&lang=ru'.format(lat=latg, lon=long))
data2 = json.loads(my_req2.text)
print(data2['name'], '-', data2['weather'][0]['main'])"""