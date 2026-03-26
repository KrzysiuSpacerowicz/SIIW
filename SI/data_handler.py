import csv
import os
from datetime import datetime


def load_csv(sciezka_do_pliku):
    if not os.path.exists(sciezka_do_pliku):
        print(f"BŁĄD: Brak pliku: {sciezka_do_pliku}")
        return []

    lista_wynikowa = []
    with open(sciezka_do_pliku, encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        for wiersz in reader:
            lista_wynikowa.append(wiersz)
    return lista_wynikowa


def get_active_services(folder_path, data_string):
    calendar = load_csv(os.path.join(folder_path, "calendar.txt"))
    calendar_dates = load_csv(os.path.join(folder_path, "calendar_dates.txt"))

    data_objekt = datetime.strptime(data_string, "%Y%m%d")
    numer_dnia = data_objekt.weekday()
    dni_tygodnia_kolumny = ["monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday"]
    nazwa_kolumny = dni_tygodnia_kolumny[numer_dnia]
    aktywne_uslugi = set()

    for wiersz in calendar:
        if wiersz['start_date'] <= data_string <= wiersz['end_date']:
            if wiersz[nazwa_kolumny] == '1':
                aktywne_uslugi.add(wiersz['service_id'])

    for wiersz in calendar_dates:
        if wiersz['date'] == data_string:
            service_id = wiersz['service_id']
            if wiersz['exception_type'] == '1':
                aktywne_uslugi.add(service_id)
            elif wiersz['exception_type'] == '2':
                if service_id in aktywne_uslugi:
                    aktywne_uslugi.remove(service_id)

    return aktywne_uslugi