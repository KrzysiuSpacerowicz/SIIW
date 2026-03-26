import math


def parse_time(time_str):
    czesci = time_str.split(':')
    godzina = int(czesci[0])
    minuta = int(czesci[1])
    sekunda = int(czesci[2])

    suma_sekund = godzina * 3600 + minuta * 60 + sekunda
    return suma_sekund


def format_time(sekundy_calkowite):
    h = sekundy_calkowite // 3600
    m = (sekundy_calkowite % 3600) // 60
    s = sekundy_calkowite % 60
    return f"{h:02d}:{m:02d}:{s:02d}"


def haversine(lat1, lon1, lat2, lon2):
    R = 6371.0
    d_lat = math.radians(lat2 - lat1)
    d_lon = math.radians(lon2 - lon1)

    a = (math.sin(d_lat / 2) ** 2 + math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) * math.sin(d_lon / 2) ** 2)
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
    odleglosc = R * c
    return odleglosc