import metodusok

lines = metodusok.beolvas()
films = metodusok.split_data(lines=lines)
legrovidebb = metodusok.legrovidebb_film(films=films)
legalabb = metodusok.megszamlalas(films=films)
metodusok.fileba_ir(db=legalabb)
print(f"A legrövidebb filmnek a címe: {legrovidebb}\nLegalább 110perces filmek száma: {legalabb}")
kerdes = metodusok.beker()
keres = metodusok.keres(films=films,kerdes=kerdes)
metodusok.talaltok(keres)
rendezesek_szama = metodusok.ki_mennyit_rendezett(films=films)
print(rendezesek_szama)
