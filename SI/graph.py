import os
from tools import parse_time
from data_handler import load_csv, get_active_services


def pobierz_kolejnosc_przystanku(element_stop_times):
    return int(element_stop_times['stop_sequence'])

class TransportGraph:
    def __init__(self, folder_path, date_str):
        self.folder_path = folder_path
        self.date_str = date_str

        self.stops = {}  # parent_id -> {name, lat, lon}
        self.node_map = {}  # stop_id -> parent_id (peron -> stacja)
        self.adj = {}  # parent_id -> lista krawędzi (odjazdów)
        self.name_to_id = {}  # "wrocław główny" -> parent_id

        self._load_data()

    def _load_data(self):
        stops_raw = load_csv(os.path.join(self.folder_path, "stops.txt"))
        for s in stops_raw:
            stop_id = s['stop_id']

            parent = s['parent_station']
            if not parent:
                parent = stop_id

            self.node_map[stop_id] = parent

            if parent not in self.stops:
                self.stops[parent] = {
                    'name': s['stop_name'],
                    'lat': float(s['stop_lat']),
                    'lon': float(s['stop_lon'])
                }
                nazwa_mala = s['stop_name'].lower()
                self.name_to_id[nazwa_mala] = parent

        aktywne_id = get_active_services(self.folder_path, self.date_str)
        routes_raw = load_csv(os.path.join(self.folder_path, "routes.txt"))
        trips_raw = load_csv(os.path.join(self.folder_path, "trips.txt"))

        nazwy_linii = {}
        for r in routes_raw:
            nazwa = r['route_short_name']
            if not nazwa:
                nazwa = r['route_long_name']
            nazwy_linii[r['route_id']] = nazwa

        aktywne_tripy = {}
        for t in trips_raw:
            trip_id = t['trip_id']
            if t['service_id'] in aktywne_id:
                route_id = t['route_id']
                aktywne_tripy[trip_id] = nazwy_linii[route_id]


        stop_times = load_csv(os.path.join(self.folder_path, "stop_times.txt"))


        pociagi_rozklady = {}
        for st in stop_times:
            tid = st['trip_id']
            if tid in aktywne_tripy:
                if tid not in pociagi_rozklady:
                    pociagi_rozklady[tid] = []
                pociagi_rozklady[tid].append(st)

        # krawędzie
        for tid, przystanki_kursu in pociagi_rozklady.items():
            przystanki_kursu.sort(key=pobierz_kolejnosc_przystanku)

            nazwa_linii = aktywne_tripy[tid]

            for i in range(len(przystanki_kursu) - 1):
                obecny = przystanki_kursu[i]
                nastepny = przystanki_kursu[i + 1]

                start_node = self.node_map[obecny['stop_id']]
                cel_node = self.node_map[nastepny['stop_id']]

                krawedz = {
                    'to': cel_node,
                    'dep': parse_time(obecny['departure_time']),
                    'arr': parse_time(nastepny['arrival_time']),
                    'route': nazwa_linii,
                    'trip_id': tid
                }
                if start_node not in self.adj:
                    self.adj[start_node] = []
                self.adj[start_node].append(krawedz)

    def get_node_by_name(self, nazwa_przystanku):
        return self.name_to_id.get(nazwa_przystanku.lower())