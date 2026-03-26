import heapq
from SI.tools import parse_time, haversine


def heurystyka_czasowa(graf, wezel_obecny, wezel_cel):
    lat1 = graf.stops[wezel_obecny]['lat']
    lon1 = graf.stops[wezel_obecny]['lon']
    lat2 = graf.stops[wezel_cel]['lat']
    lon2 = graf.stops[wezel_cel]['lon']

    dystans_km = haversine(lat1, lon1, lat2, lon2)
    v_max_km_s = 180.0 / 3600.0
    optymistyczny_czas_sekundy = dystans_km / v_max_km_s

    return optymistyczny_czas_sekundy


def astar_czas(graf, nazwa_start, nazwa_cel, czas_startu_str):
    start_id = graf.get_node_by_name(nazwa_start)
    cel_id = graf.get_node_by_name(nazwa_cel)

    if not start_id or not cel_id:
        return None, "Nie znaleziono stacji."

    czas_startu_sekundy = parse_time(czas_startu_str)

    # kolejka dodatkowo przechowuje koszt
    kolejka = []

    h_start = heurystyka_czasowa(graf, start_id, cel_id)
    heapq.heappush(kolejka, (czas_startu_sekundy + h_start, czas_startu_sekundy, start_id))

    najlepsze_czasy = {start_id: czas_startu_sekundy}
    poprzednik = {}

    # iteracje = 0
    while len(kolejka) > 0:
        obecny_f, obecny_czas, obecny_wezel = heapq.heappop(kolejka)
        # iteracje+=1
        if obecny_wezel == cel_id:
            break
        if obecny_czas > najlepsze_czasy.get(obecny_wezel, float('inf')):
            continue

        if obecny_wezel in graf.adj:
            for krawedz in graf.adj[obecny_wezel]:
                czas_odjazdu = krawedz['dep']
                czas_przyjazdu = krawedz['arr']
                sasiad_id = krawedz['to']

                if czas_odjazdu >= obecny_czas:
                    dotychczasowy_najlepszy_czas = najlepsze_czasy.get(sasiad_id, float('inf'))

                    if czas_przyjazdu < dotychczasowy_najlepszy_czas:
                        najlepsze_czasy[sasiad_id] = czas_przyjazdu
                        poprzednik[sasiad_id] = (obecny_wezel, krawedz)


                        h_cost = heurystyka_czasowa(graf, sasiad_id, cel_id)
                        f_cost = czas_przyjazdu + h_cost

                        heapq.heappush(kolejka, (f_cost, czas_przyjazdu, sasiad_id))

    # print(iteracje)
    if cel_id not in poprzednik:
        return None, "Nie znaleziono trasy."

    sciezka = []
    obecny = cel_id

    while obecny != start_id:
        pop, kraw = poprzednik[obecny]
        sciezka.append({'z_wezla': pop, 'do_wezla': obecny, 'krawedz': kraw})
        obecny = pop

    sciezka.reverse()
    czas_podrozy = najlepsze_czasy[cel_id] - czas_startu_sekundy

    return sciezka, czas_podrozy