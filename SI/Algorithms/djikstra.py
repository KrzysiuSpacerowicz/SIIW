import heapq
from SI.tools import parse_time


def dijkstra_czas(graf, nazwa_start, nazwa_cel, czas_startu_str):
    start_id = graf.get_node_by_name(nazwa_start)
    cel_id = graf.get_node_by_name(nazwa_cel)

    if not start_id or not cel_id:
        return None, "Nie znaleziono stacji startowej lub końcowej."

    czas_startu_sekundy = parse_time(czas_startu_str)

    #dla kazdego wezla peak time
    kolejka = []
    heapq.heappush(kolejka, (czas_startu_sekundy, start_id))
    najlepsze_czasy = {start_id: czas_startu_sekundy}

    poprzednik = {}

    # iteracje = 0
    while len(kolejka) > 0:
        obecny_czas, obecny_wezel = heapq.heappop(kolejka)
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
                    dotychczasowy_najlepszy_czas_sasiada = najlepsze_czasy.get(sasiad_id, float('inf'))

                    if czas_przyjazdu < dotychczasowy_najlepszy_czas_sasiada:
                        najlepsze_czasy[sasiad_id] = czas_przyjazdu
                        poprzednik[sasiad_id] = (obecny_wezel, krawedz)
                        heapq.heappush(kolejka, (czas_przyjazdu, sasiad_id))
    # print(iteracje)
    if cel_id not in poprzednik:
        return None, "Nie znaleziono trasy (brak połączeń)."
    sciezka = []
    obecny = cel_id

    while obecny != start_id:
        poprzedni_wezel, uzyta_krawedz = poprzednik[obecny]
        sciezka.append({
            'z_wezla': poprzedni_wezel,
            'do_wezla': obecny,
            'krawedz': uzyta_krawedz
        })
        obecny = poprzedni_wezel

    sciezka.reverse()
    czas_podrozy = najlepsze_czasy[cel_id] - czas_startu_sekundy

    return sciezka, czas_podrozy