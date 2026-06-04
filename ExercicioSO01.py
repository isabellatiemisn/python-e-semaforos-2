import multiprocessing
import random
import time

# variáveis globais (serão inicializadas corretamente depois)
sem_area = None
sem_norte = None
sem_sul = None


def init(area, norte, sul):
    global sem_area, sem_norte, sem_sul
    sem_area = area
    sem_norte = norte
    sem_sul = sul


def manobrar(id):
    print("O avião", id, "iniciou a manobra")
    tempo = random.randint(300, 700)
    time.sleep(tempo/ 1000)


def taxiar(id):
    print("O avião", id, "iniciou o taxiamento")
    tempo = random.randint(300, 700)
    time.sleep(tempo/ 1000)

def decolar(id):
    print("O avião", id, "iniciou a decolagem")
    tempo = random.randint(300, 700)
    time.sleep(tempo/ 1000)

def afastar(id):
    print("O avião", id, "começou a se afastar")
    tempo = random.randint(300, 700)
    time.sleep(tempo/ 1000)
    print ("O avião", id, "se afastou")

def aviao(id):
    pista = random.randint(0, 1)
    with sem_area:
        if (pista == 0):
            print("Avião", id, "escolheu pista norte")
            with sem_norte:
                manobrar(id)
                taxiar(id)
                decolar(id)
                afastar(id)
        else:
            print("Avião", id, "escolheu pista sul")
            with sem_sul:
                manobrar(id)
                taxiar(id)
                decolar(id)
                afastar(id)

def main():
    avioes = [0] * 12
    for i in range(12):
        avioes[i] = i + 1

    sem_area_local = multiprocessing.Semaphore(2)
    sem_norte_local = multiprocessing.Semaphore(1)
    sem_sul_local = multiprocessing.Semaphore(1)

    with multiprocessing.Pool(
        processes=12,
        initializer=init,
        initargs=(sem_area_local, sem_norte_local, sem_sul_local)
    ) as pool:
        pool.map(aviao, avioes)


if __name__ == "__main__":
    main()