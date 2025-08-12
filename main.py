import requests
from datetime import datetime
import time

# Wysyła ping do podanego URL i zapisuje wynik do pliku pings.txt
def pingGoogle(url):
    try:
        # Wysyła żądanie HTTP GET
        response = requests.get(url)

        # Sprawdza status odpowiedzi
        if response.status_code == 200:
            content = f"Ping successful - {getCurrentTime()}"
        else:
            content = f"Ping failed with status code: {response.status_code} - {getCurrentTime()}"
    except requests.exceptions.ConnectionError:
        # Obsługa błędu połączenia
        content = f"Ping failed due to connection error - {getCurrentTime()}"
    
    print(content)
    saveToFile(content)


# Zapisuje wynik pingu do pliku pings.txt
def saveToFile(content):
    with open("pings.txt", "a") as file:  # Tryb zapisu nadpisuje plik
        file.write(content + "\n")

# Zwraca aktualny czas w formacie ROK-MIESIĄC-DZIEŃ GODZINA:MINUTA:SEKUNDA
def getCurrentTime():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

# URL do pingowania
url = "https://www.google.com"

# Czestotliwosc wysyłania requestow (sekundy)
interval = 5

# Wysylaj pingi co 5 sekund w petli
while True:
    pingGoogle(url)
    time.sleep(5)