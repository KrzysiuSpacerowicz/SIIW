import heapq
from SI.tools import parse_time


def astar_przesiadki(graf, nazwa_start, nazwa_cel, czas_startu_str):
    start_id = graf.get_node_by_name(nazwa_start)
    cel_id = graf.get_node_by_name(nazwa_cel)

    if not start_id or not cel_id:
        return None, "Nie znaleziono stacji."

    czas_startu_sekundy = parse_time(czas_startu_str)

    # liczba_przesiadek, obecny_czas, obecny_wezel, last_trip_id
    kolejka = []
    heapq.heappush(kolejka, (0, czas_startu_sekundy, start_id, None))

    odwiedzone = {}
    poprzednik = {}

    while kolejka:
        przesiadki, czas, wezel, last_trip = heapq.heappop(kolejka)
        if wezel == cel_id:
            return odtworz_sciezke_przesiadki(poprzednik, start_id, cel_id, last_trip), przesiadki
        state = (wezel, last_trip)
        if przesiadki > odwiedzone.get(state, float('inf')):
            continue

        if wezel in graf.adj:
            for krawedz in graf.adj[wezel]:
                if krawedz['dep'] >= czas:
                    nowy_trip = krawedz['trip_id']

                    koszt_przesiadki = 0
                    if last_trip is not None and nowy_trip != last_trip:
                        koszt_przesiadki = 1

                    nowe_przesiadki = przesiadki + koszt_przesiadki
                    nowy_czas = krawedz['arr']
                    sasiad_id = krawedz['to']

                    nowy_state = (sasiad_id, nowy_trip)
                    if nowe_przesiadki < odwiedzone.get(nowy_state, float('inf')):
                        odwiedzone[nowy_state] = nowe_przesiadki
                        poprzednik[(sasiad_id, nowy_trip)] = (wezel, krawedz, last_trip)
                        heapq.heappush(kolejka, (nowe_przesiadki, nowy_czas, sasiad_id, nowy_trip))

    return None, "Nie znaleziono trasy."


def odtworz_sciezke_przesiadki(poprzednik, start_id, cel_id, last_trip):
    sciezka = []
    obecny = (cel_id, last_trip)

    while obecny[0] != start_id:
        pop_wezel, krawedz, pop_trip = poprzednik[obecny]
        sciezka.append({'z_wezla': pop_wezel, 'do_wezla': obecny[0], 'krawedz': krawedz})
        obecny = (pop_wezel, pop_trip)

    sciezka.reverse()
    return sciezka