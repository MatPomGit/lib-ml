# lib-ml: roadmapa

**Wersja planu:** 1.0.0 · **Data:** 2026-12-03 · **Priorytet:** P1 (kolejny etap po P0)
**Szacunek:** 2–3 PR do odbioru zaplanowanego zakresu. To liczba pakietów pracy, nie procent gotowości ani gwarancja wydania.

## Punkt wyjścia

0.1.0: `iou`, metryki zliczeniowe, AP i podział według grup działają w kodzie; `PROJECT_STATE.yaml` nadal odsyła do konfiguracji szkieletu.

Wersja źródłowa zapisana w metadanych: `0.1.0`.

Źródła: [main 56db507003](https://github.com/MatPomGit/lib-ml/commit/56db507003242bb16301c197b69f01b0d228733f) · [README](https://github.com/MatPomGit/lib-ml/blob/56db507003242bb16301c197b69f01b0d228733f/README.md) · [PROJECT_STATE.yaml](https://github.com/MatPomGit/lib-ml/blob/56db507003242bb16301c197b69f01b0d228733f/PROJECT_STATE.yaml) · [kod](https://github.com/MatPomGit/lib-ml/blob/56db507003242bb16301c197b69f01b0d228733f/src/lib_ml/__init__.py).

## Kolejność realizacji

1. **Pierwsze zadanie.** Uzgodnić kontrakt publicznego API z kodem: format bbox, agregacja remisów w AP, `None` dla nieokreślonych ilorazów i proporcje grup, nie rekordów.
2. **Weryfikacja.** Porównać IoU i AP z niezależnym wynikiem referencyjnym na małych tablicach. Sprawdzić puste klasy, remisy, grupy o różnych rozmiarach, deterministyczność i brak przecieku grup między zbiorami.
3. **Odbiór i dalszy zakres.** Dodać jeden przykład u odbiorcy, np. `app-ml-lab` jako kandydat, po potwierdzeniu użycia. Nie dodawać backendu treningowego.

## Kryterium zamknięcia

Pakiet albo minimalny przepływ offline zweryfikowany poza checkoutem, udokumentowane testy na docelowym SHA i jeden opisany przypadek użycia. Walidacja urządzenia wyłącznie tam, gdzie jest wymagana przez zakres. Stabilne wydanie wymaga dodatkowo niezależnej recenzji, licencji, zgodności kontraktu, autoryzacji oraz testu instalacji wydanego artefaktu.
