class Alumne:
    def __init__(self, nom):
        self.nom = nom
        self.notes = []

    def afegir_nota(self, nota):
        if nota > 1 and nota <= 10:
            self.notes.append(nota)

    def calcular_mitjana(self):
        if self.notes == []:
            return 0
        else:
            return sum(self.notes) / len(self.notes)

    def esta_aprovat(self):
        Alumne.calcular_mitjana(self)
        if Alumne.calcular_mitjana(self) >= 5:
            return True
        elif Alumne.calcular_mitjana(self) < 5:
            return False