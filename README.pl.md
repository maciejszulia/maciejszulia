<div align="center">

# Maciej Szulia

**Full-stack developer poziomu mid i inżynier AI**

Agentic engineering: wymagania, koordynacja agentów AI, odbiór na testach.<br>
Systemy webowe i API w produkcji. Narzędzia dla programistów i języki kontrolowane dla agentów AI.

[English](README.md) | Polski

**2** systemy w produkcji | **2268** commitów w tych systemach od lipca 2026 | **55** publicznych repozytoriów<br>
<sub>Pomiar z 2026-12-01.</sub>

</div>

## Jak pracuję

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/how-i-work-dark.pl.svg">
    <img src="assets/how-i-work-light.pl.svg" alt="Diagram. Górny wiersz od lewej: wymagania, sesja lidera, druga sesja, testy, produkcja. Pod 4 pierwszymi etapami stoją 4 publiczne narzędzia: PK i CE, claude-code-skills, tractatus-skills, pullrequest-sandbox." width="830">
  </picture>
</p>

2 sesje agentów pracują jako para: pierwsza planuje i ocenia, druga mierzy i pisze kod.

Dwaj agenci Hermes na lokalnym modelu Qwen w tmuxie: agroharness planuje i sprawdza, agroworker wykonuje 1 zadanie naraz.

<p align="center"><img src="assets/local-agents-tmux.png" alt="Terminal z 2 panelami Hermes Agent: u góry agroharness, u dołu agroworker, oba na lokalnym modelu Qwen." width="620"></p>

## W produkcji

- **[agrocamping.eu](https://www.agrocamping.eu/)**: serwis rezerwacyjny w 3 językach z własnym API i płatnościami. Działający obiekt noclegowy przyjmuje tu rezerwacje. [Jak to działa](case-studies/agrocamping-website.md)
- **Panel recepcji**: system, na którym pracuje recepcja: rezerwacje, poczta, WhatsApp, rozliczenia. [Jak to działa](case-studies/agrocamping-reception.md)

Kod tych 2 systemów jest prywatny. Pokazuję go na żywo, człowiekowi.

## Praca publiczna

| Obszar | Repozytorium | Co robi |
|---|---|---|
| Języki kontrolowane | [polszczyzna-kontrolowana](https://github.com/maciejszulia/polszczyzna-kontrolowana) | 32 reguły, po których zdanie po polsku ma jedno znaczenie; linter i skill dla Claude. |
| | [controlled-english](https://github.com/maciejszulia/controlled-english) | Controlled English (CE): reguły, po których zdanie po angielsku ma jedno znaczenie; dla specyfikacji, pull requestów i briefów agentów; skill dla Claude. |
| | [pk-rewriter](https://github.com/maciejszulia/pk-rewriter) | Lokalne modele Qwen przepisują polskie instrukcje na Polszczyznę Kontrolowaną; linter sprawdza każdy wynik. |
| Agenci AI | [claude-code-skills](https://github.com/maciejszulia/claude-code-skills) | 9 skilli i hooki, które pilnują moich agentów AI. |
| | [tractatus-skills](https://github.com/maciejszulia/tractatus-skills) | Skille, które wypisują, co musi być prawdą, zanim agent zacznie pracę i zanim zgłosi „zrobione”. |
| | [rag-agrocamping](https://github.com/maciejszulia/rag-agrocamping) | Lokalne wyszukiwanie w dokumentach (RAG) w plikach Markdown na wektorach TF-IDF; działa w pełni offline. |
| Narzędzia dla programistów | [pullrequest-sandbox](https://github.com/maciejszulia/pullrequest-sandbox) | Uruchamia kod niezaufanego repozytorium i testuje otwarte pull requesty scalone z `main`, w kontenerach Docker bez sieci. |
| | [agro-kubernetes](https://github.com/maciejszulia/agro-kubernetes) | Laboratorium Kubernetes na 2 telefonach Xperia XA2 bez roota, ze zmierzonym stanem. |
| | [dwm-bar-scripts](https://github.com/maciejszulia/dwm-bar-scripts) | Skrypty paska stanu mojego pulpitu dwm: alerty pogodowe, CPU, GPU, limity użycia AI. |
| Matematyka i grafy | [millennium-models](https://github.com/maciejszulia/millennium-models) | Minimalne modele 7 problemów milenijnych. |
| | [neurophify](https://github.com/maciejszulia/neurophify) | Graf wiedzy w 3D w kształcie mózgu. |
| Mody do gier | [ghostfence](https://github.com/maciejszulia/ghostfence) | Fork Brutal Morrowind na OpenMW (C++, Lua): A-Life w stylu Stalkera i emisje zarazy z Czerwonej Góry. |

Każde repozytorium, usługa i narzędzie: [szczegóły](details.pl.md).

## Open source

- **[blocksnetwork/blocks-sdk](https://github.com/blocksnetwork/blocks-sdk)**: 2 pull requesty do dokumentacji ([#52](https://github.com/blocksnetwork/blocks-sdk/pull/52), [#54](https://github.com/blocksnetwork/blocks-sdk/pull/54)) i 2 zgłoszenia błędów ([#53](https://github.com/blocksnetwork/blocks-sdk/issues/53), [#55](https://github.com/blocksnetwork/blocks-sdk/issues/55)).
- **[incident201/brutal-morrowind](https://github.com/incident201/brutal-morrowind)**: [#17](https://github.com/incident201/brutal-morrowind/issues/17), [#18](https://github.com/incident201/brutal-morrowind/issues/18), [#19](https://github.com/incident201/brutal-morrowind/issues/19); ghostfence to mój fork tego projektu.
- **Leonida**: pull requesty, review z krokami do odtworzenia i propozycja narzędzi w repozytorium z 4188 otwartymi pull requestami (2026-11-23). [Opis przypadku: 1667 pull requestów w 1 przebiegu](case-studies/leonida-merge-sweep.md) (po angielsku) | [ile czasu, energii i pieniędzy oszczędza](case-studies/leonida-oszczednosci.pl.md).

## Kod pisany ręcznie (studia 2020–2024)

Ten kod napisałem sam na studiach informatycznych na UWM, zanim zacząłem pracować z agentami AI. Repozytoria mają oryginalną historię commitów.

<p align="center">
  <img src="assets/ai-code-vs-human-code.jpg" alt="Mem: ten sam kod Hello World dostaje grymas pod etykietą Ai code i zachwyt pod etykietą Code, human-written." width="560">
</p>

- **[AiSD](https://github.com/maciejszulia/AiSD)**: algorytmy i struktury danych w Pythonie: lista jednokierunkowa, kolejka, stos, drzewo, drzewo BST, z testami. 49 commitów, 2021–2022.
- **[po-bitbucket-copy](https://github.com/maciejszulia/po-bitbucket-copy)**: programowanie obiektowe w Javie: 5 list zadań, kolokwium i zadania egzaminacyjne. 63 commity, 2021–2022.
- **[C-prace-domowa](https://github.com/maciejszulia/C-prace-domowa)**: programowanie strukturalne w C: zadania w 3 rozdziałach, w tym wskaźniki. 2021.
- **[ProgDekl](https://github.com/maciejszulia/ProgDekl)**: programowanie deklaratywne w Prologu: 10 laboratoriów i projekt zespołowy. 2023.
- **[python-uwm](https://github.com/maciejszulia/python-uwm)**: prace domowe z Pythona: funkcje i moduły, pliki, klasy, NumPy, pandas. 33 commity, 2021.
- **[Simple-Password-Generator](https://github.com/maciejszulia/Simple-Password-Generator)**: mały własny projekt: generator haseł z interfejsem Tkinter. 2021–2023.

18 kolejnych repozytoriów z czasów studiów jest publicznych na [moim profilu](https://github.com/maciejszulia?tab=repositories).

## Więcej

[Jak moje modele dzielą pracę](https://github.com/maciejszulia/claude-code-skills/blob/main/docs/model-routing.pl.md) | [Każde repozytorium, usługa i narzędzie](details.pl.md) | [Kod według języków](details.pl.md#języki) | [Zapis weryfikacji](verification.md) | [Dane gości i licencje](engineering-practices.md) | [Dlaczego prośba do maszyny jest niebezpieczna](notes/why-ai-is-dangerous.pl.md) | [Filozofia](https://github.com/maciejszulia/philosophy)

## Kontakt i linki

[CV i strona](https://maciejszulia.github.io) | [LinkedIn](https://www.linkedin.com/in/maciej-szulia) | [GitLab](https://gitlab.com/maciejszulia) | [Useme (zlecenia)](https://useme.com/pl/roles/contractor/maciej-szulia,706953/) | maciej.szulia@gmail.com

---

> Jako człowiek mam wolę, uwagę i odpowiedzialność.

<p align="center">
  <img src="assets/me-and-my-homeboy-thinking.jpg" alt="Dwie narlugi w niebieskiej wodzie: jedna patrzy w obiektyw, druga opiera na niej głowę z góry." width="560">
</p>

<p align="center"><em>me and my homeboy when we think (we dont do that often, maybe an hour a week..)</em></p>
