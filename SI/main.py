import os
import sys
import time
from graph import TransportGraph
from tools import format_time
from Algorithms.djikstra import dijkstra_czas
from Algorithms.astar import astar_czas
from Algorithms.astar_v2 import astar_przesiadki
from cz2.TabuSearch import tabu_search_tsp

def main():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(base_dir, "Data", "google_transit", "google_transit")
    date = "20260310"

    network = TransportGraph(path, date)

    "Jelcz-Laskowice-Oleśnica 21:37:00 zmiana mid trip"
    "Trzebnica-Milicz 21:37:00 normalna"
    "Lubawka-Milicz 10:00:00 dwie"
    stacja_startowa = "Lubawka"
    stacja_koncowa = "Milicz"
    czas_startu = "10:00:00"
    print("Dane startowe : "+stacja_startowa + "-" + stacja_koncowa + " " + czas_startu)

    #djikstra
    start_obliczen = time.time()
    sciezka, wynik = dijkstra_czas(network, stacja_startowa, stacja_koncowa, czas_startu)
    koniec_obliczen = time.time()
    czas_dzialania = koniec_obliczen - start_obliczen

    if sciezka is None:
        print(f"Błąd: {wynik}", file=sys.stderr)
        return

    print("DJIKSTRA czas", end="\n")
    for krok in sciezka:
        nazwa_z = network.stops[krok['z_wezla']]['name']
        nazwa_do = network.stops[krok['do_wezla']]['name']
        krawedz = krok['krawedz']
        odjazd_str = format_time(krawedz['dep'])
        przyjazd_str = format_time(krawedz['arr'])
        linia = krawedz['route']
        print(f"{nazwa_z} -> {nazwa_do} | linia {linia} | {odjazd_str} -> {przyjazd_str}")

    print()
    print(f"\n[KRYTERIUM OPTYMALIZACJI] Czas przejazdu: {wynik} s ({format_time(wynik)})", file=sys.stderr)
    print(f"[CZAS OBLICZEŃ] {czas_dzialania:.4f} sekund", file=sys.stderr)
    print()

    print("A* czas ", end="\n")
    # A*
    sciezka, wynik = astar_czas(network, stacja_startowa, stacja_koncowa, czas_startu)

    koniec_obliczen = time.time()
    czas_dzialania = koniec_obliczen - start_obliczen

    if sciezka is None:
        print(f"Błąd: {wynik}", file=sys.stderr)
        return

    for krok in sciezka:
        nazwa_z = network.stops[krok['z_wezla']]['name']
        nazwa_do = network.stops[krok['do_wezla']]['name']
        krawedz = krok['krawedz']
        odjazd_str = format_time(krawedz['dep'])
        przyjazd_str = format_time(krawedz['arr'])
        print(f"{nazwa_z} -> {nazwa_do} | linia {krawedz['route']} | {odjazd_str} -> {przyjazd_str}")

    print(f"\n[KRYTERIUM OPTYMALIZACJI] Czas przejazdu (A*): {wynik} s ({format_time(wynik)})", file=sys.stderr)
    print(f"[CZAS OBLICZEŃ A*] {czas_dzialania:.5f} sekund", file=sys.stderr,end="\n")

    #A*v2
    print("A* przesiadki ", end="\n")
    start_obliczen = time.time()
    sciezka, wynik_p = astar_przesiadki(network, stacja_startowa, stacja_koncowa, czas_startu)
    koniec_obliczen = time.time()

    if sciezka:
        for krok in sciezka:
            nazwa_z = network.stops[krok['z_wezla']]['name']
            nazwa_do = network.stops[krok['do_wezla']]['name']
            k = krok['krawedz']
            print(f"{nazwa_z} -> {nazwa_do} | linia {k['route']} | {format_time(k['dep'])} -> {format_time(k['arr'])}")

        print(f"\n[KRYTERIUM OPTYMALIZACJI] Liczba przesiadek: {wynik_p}", file=sys.stderr)
        print(f"[CZAS OBLICZEŃ] {(koniec_obliczen - start_obliczen):.5f} s", file=sys.stderr)
    print()


    #Tabu
    print("TabuSearch", end="\n")
    # unique trasa od pierwszej po wszystkich
    cele_podrozy = [
        "Wrocław Główny",
        "Legnica",
        "Brzeg",
        "Świdnica Miasto",
        "Strzelin"
    ]
    czas_startu = "09:00:00"

    start_tsp = time.time()
    trasa, koszt, detale = tabu_search_tsp(network, cele_podrozy, czas_startu, iteracje=5)
    koniec_tsp = time.time()
    print("\nNAJLEPSZA KOLEJNOŚĆ ODWIEDZIN:")
    print(" -> ".join(trasa))

    print("\nSZCZEGÓŁY POŁĄCZEŃ:")
    for odcinek in detale:
        for krok in odcinek:
            n1 = network.stops[krok['z_wezla']]['name']
            n2 = network.stops[krok['do_wezla']]['name']
            k = krok['krawedz']
            print(f"  {n1} -> {n2} ({k['route']}) | {format_time(k['dep'])} -> {format_time(k['arr'])}")
    print(f"\n[KRYTERIUM] Całkowity czas: {format_time(koszt)}", file=sys.stderr)
    print(f"[CZAS OBLICZEŃ TSP] {(koniec_tsp - start_tsp):.2f} s", file=sys.stderr)
    print()

if __name__ == "__main__":
    main()