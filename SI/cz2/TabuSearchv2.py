import random
import copy
from SI.Algorithms.astar import astar_czas
from SI.tools import format_time


def oblicz_calkowity_czas_trasy(graf, lista_stacji, czas_startu_str):
    obecny_czas = czas_startu_str
    calkowity_czas_sekundy = 0
    pelna_sciezka_detale = []

    for i in range(len(lista_stacji) - 1):
        start = lista_stacji[i]
        cel = lista_stacji[i + 1]

        sciezka, czas_odcinka = astar_czas(graf, start, cel, obecny_czas)

        if sciezka is None:
            return float('inf'), []

        calkowity_czas_sekundy += czas_odcinka

        ostatnia_krawedz = sciezka[-1]['krawedz']
        obecny_czas = format_time(ostatnia_krawedz['arr'])
        pelna_sciezka_detale.append(sciezka)

    return calkowity_czas_sekundy, pelna_sciezka_detale


def tabu_search_tsp(graf, stacje_do_odwiedzenia, czas_startu, iteracje=10):
    tabu_limit = max(2, int(len(stacje_do_odwiedzenia) * 0.75))

    najlepsza_trasa = list(stacje_do_odwiedzenia)
    najlepszy_koszt, _ = oblicz_calkowity_czas_trasy(graf, najlepsza_trasa, czas_startu)

    obecna_trasa = list(najlepsza_trasa)

    lista_tabu = []


    for i in range(iteracje):
        najlepszy_sasiad = None
        najlepszy_koszt_sasiada = float('inf')


        ile = 3
        wszystkie_pary=[]
        for j in range(1, len(obecna_trasa) - 1):
            for k in range(j + 1, len(obecna_trasa)):
                wszystkie_pary.append((j,k))

        wybrane_pary=[]
        while len(wybrane_pary)!=ile:
            index = random.randint(1,len(wszystkie_pary)-1)
            if wszystkie_pary[index] not in wybrane_pary:
                wybrane_pary.append(wszystkie_pary[index])

        print(wybrane_pary)
        for para in wybrane_pary:
            print(para,para[0])

            sasiad = list(obecna_trasa)
            sasiad[para[0]], sasiad[para[1]] = sasiad[para[1]], sasiad[para[0]]

            koszt, _ = oblicz_calkowity_czas_trasy(graf, sasiad, czas_startu)

            czy_w_tabu = sasiad in lista_tabu

            # aspiracja
            if not czy_w_tabu or (czy_w_tabu and koszt < najlepszy_koszt):
                 if koszt < najlepszy_koszt_sasiada:
                    najlepszy_koszt_sasiada = koszt
                    najlepszy_sasiad = sasiad


        # pełne sąsiedztwo bez probkowania
        # for j in range(1, len(obecna_trasa) - 1):
        #     for k in range(j + 1, len(obecna_trasa)):
        #         sasiad = list(obecna_trasa)
        #         sasiad[j], sasiad[k] = sasiad[k], sasiad[j]
        #
        #         koszt, _ = oblicz_calkowity_czas_trasy(graf, sasiad, czas_startu)
        #
        #         czy_w_tabu = sasiad in lista_tabu
        #
        #         # aspiracja
        #         if not czy_w_tabu or (czy_w_tabu and koszt < najlepszy_koszt):
        #             if koszt < najlepszy_koszt_sasiada:
        #                 najlepszy_koszt_sasiada = koszt
        #                 najlepszy_sasiad = sasiad

        if najlepszy_sasiad:
            obecna_trasa = najlepszy_sasiad
            lista_tabu.append(obecna_trasa)

            if len(lista_tabu) > tabu_limit:
                lista_tabu.pop(0)

            if najlepszy_koszt_sasiada < najlepszy_koszt:
                najlepszy_koszt = najlepszy_koszt_sasiada
                najlepsza_trasa = najlepszy_sasiad
                print(f"Iteracja {i}: Znaleziono lepszą trasę: {format_time(najlepszy_koszt)}")

    final_koszt, detale = oblicz_calkowity_czas_trasy(graf, najlepsza_trasa, czas_startu)
    return najlepsza_trasa, final_koszt, detale