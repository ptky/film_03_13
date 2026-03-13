import filmek
def beolvas():
    with open("film.txt", "r",encoding="utf8") as f:
        lines = f.readlines()[1:]
    return lines

def split_data(lines):
    films = []
    for i in range(len(lines)):
        piece = lines[i].split(";")
        film = filmek.Filmek(piece[0],piece[1],piece[2],piece[3],piece[4])
        films.append(film)
    return films
        
def legrovidebb_film(films):
    index_num = 0
    n = films[0].perc
    for i in range(len(films)):
        if films[i].perc < n:
            n = films[i].perc
            index_num = i
    return films[index_num].cim

def megszamlalas(films):
    db = 0
    for i in range(len(films)):
        if films[i].perc >= 110:
            db+=1
    return db

def fileba_ir(db):
    with open("output.txt","w",encoding="utf8") as f:
        f.write(f"Legalább 110perces filmek száma: {db}")

def beker():
    kerdes = input("Adj meg egy színész nevét: ")
    return kerdes.lower()

def keres(films,kerdes):
    cimek = ""
    for i in range(len(films)):
        if kerdes in films[i].foszereplo.lower():
            cimek += f"{films[i].cim}\n"
    return cimek

def talaltok(cimek):
    if len(cimek) > 0:
      print(f"\nA megadott színésztől ezeket a filmeket találtam: ")
      print(f"{cimek}")


def ki_mennyit_rendezett(films):
    rendezok = {}

    for i in range(len(films)):
        if "," in films[i].rendezo:
            sorok = films[i].rendezo.split(",")
            for z in range(len(sorok)):
                rendezo = sorok[z].strip()

                if rendezo not in rendezok:
                    rendezok[rendezo] = 1
                else:
                    rendezok[rendezo] += 1

        else:
            rendezo = films[i].rendezo.strip()

            if rendezo not in rendezok:
                rendezok[rendezo] = 1
            else:
                rendezok[rendezo] += 1

    return rendezok

beolvas()