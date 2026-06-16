# Esercizi:
#Creare una classe Person , estenderla con due sottoclassi Dipendente e Studente
#Estendere Dipendenti con 2 sottoclassi Docente e Freelance
#Una classe deve essere astratta e ogni classe deve avere delle proprietà specializzanti

class Person:
    def __init__(self, nome, cognome):
        self.nome = nome
        self.cognome = cognome


class Studente(Person):
    def __init__(self, nome, cognome, facolta):
        super().__init__(nome, cognome)
        self.facolta = facolta

class Dipendente(Person):
    def __init__(self, nome, cognome, ruolo):
        super().__init__(nome, cognome)
        self.ruolo = ruolo


class Docente(Dipendente):
    def __init__(self, nome, cognome, ruolo, materia):
        super().__init__(nome, cognome, ruolo)
        self.materia = materia

class Freelance(Dipendente):
    def __init__(self, nome, cognome, ruolo, specializzazione):
        super().__init__(nome, cognome, ruolo)
        self.specializzazione = specializzazione
