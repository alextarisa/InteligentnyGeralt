import pytholog as pl

# Tworzenie bazy wiedzy
wiedzmin_kb = pl.KnowledgeBase("wiedzmin")

# Definiowanie faktów
wiedzmin_kb([
    # Potwory
    "przeklety(wilkolak)",
    "przeklety(strzyga)",
    "przeklety(poroniec)",
    "bestia(wilk)",
    "bestia(dzik)",
    "bestia(niedzwiedz)",
    "hybryda(syrena)",
    "hybryda(echnida)",
    "hybryda(sukkub)",
    "drakonid(bazyliszek)",
    "drakonid(widlogon)",
    "drakonid(feniks)",
    "istota_magiczna(dzinn)",
    "istota_magiczna(zywiolak)",
    "istota_magicza(golem)",
    "insektoid(krabopajak)",
    "insektoid(endriaga)",
    "insektoid(kikimora)",
    "ogrowaty(cyklop)",
    "ogrowaty(goliat)",
    "ogrowaty(nekker)",
    "trupojad(mglak)",
    "trupojad(alghul)",
    "trupojad(topielec)",
    "relikt(wyjec)",
    "relikt(bies)",
    "relikt(leszy)",
    "wampir(alp)",
    "wampir(bruxa)",
    "wampir(ekkima)",
    "upior(poludnica)",
    "upior(banshee)",
    "upior(morowa_dziewica)",

    "potwor(X) :- przeklety(X)",
    "potwor(X) :- bestia(X)",
    "potwor(X) :- drakonid(X)",
    "potwor(X) :- hybryda(X)",
    "potwor(X) :- istota_magiczna(X)",
    "potwor(X) :- insektoid(X)",
    "potwor(X) :- ogrowaty(X)",
    "potwor(X) :- trupojad(X)",
    "potwor(X) :- relikt(X)",
    "potwor(X) :- wampir(X)"
    "potwor(X) :- upior(X)",

    # Oleje
    "olej(olej_vs_przeklety)",
    "olej(olej_vs_bestia)",
    "olej(olej_vs_hybryda)",
    "olej(olej_vs_drakonid)",
    "olej(olej_vs_istota_magiczna)",
    "olej(olej_vs_insektoid)",
    "olej(olej_vs_ogrowaty)",
    "olej(olej_vs_trupojad)",
    "olej(olej_vs_relikt)",
    "olej(olej_vs_wampir)",
    "olej(olej_vs_upior)",

    # Podatnosci
    "podatnosc(X, olej(olej_vs_przeklety)) :- przeklety(X)",
    "podatnosc(X, olej(olej_vs_bestia)) :- bestia(X)",
    "podatnosc(X, olej(olej_vs_hybryda)) :- hybryda(X)",
    "podatnosc(X, olej(olej_vs_drakonid)) :- drakonid(X)",
    "podatnosc(X, olej(olej_vs_istota_magiczna)) :- istota_magiczna(X)",
    "podatnosc(X, olej(olej_vs_insektoid)) :- insektoid(X)",
    "podatnosc(X, olej(olej_vs_ogrowaty)) :- ogrowaty(X)",
    "podatnosc(X, olej(olej_vs_trupojad)) :- trupojad(X)",
    "podatnosc(X, olej(olej_vs_relikt)) :- relikt(X)",
    "podatnosc(X, olej(olej_vs_wampir)) :- wampir(X)",
    "podatnosc(X, olej(olej_vs_upior)) :- upior(X)",

    # Eliksiry
    "eliksir(antidotum)",
    "eliksir(filtr_petriego)",
    "eliksir(jaskolka)",
    "eliksir(wilga)",
    "eliksir(antidotum, leczenie)",
    "eliksir(filtr_petriego, moc_znakow)",
    "eliksir(jaskolka, przyspieszenie)",
    "eliksir(wilga, odpornosc)",
    "eliksir(antidotum, leczenie, X) :- cena_antidotum(X)",

    # Ceny
    "cena(eliksir(antidotum), 300)",
    "cena(eliksir(filtr_petriego), 100)",
    "cena(eliksir(jaskolka), 100)",
    "cena(eliksir(wilga), 150)",

])

print(wiedzmin_kb.query(pl.Expr("potwor(X)")))
print(wiedzmin_kb.query(pl.Expr("olej(X)")))
print(wiedzmin_kb.query(pl.Expr("podatnosc(X, olej(olej_vs_bestia))")))



