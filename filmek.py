class Filmek:
    def __init__(self,cim,rendezo,foszereplo,ev,perc):
        self.cim = str(cim)
        self.rendezo = str(rendezo)
        self.foszereplo = str(foszereplo)
        self.ev = int(ev)
        self.perc = int(perc)
    def __str__(self):
        return f"{self.cim}, {self.rendezo}, {self.rendezo}, {self.foszereplo}, {self.ev}, {self.perc}"
        
    
    
    
        