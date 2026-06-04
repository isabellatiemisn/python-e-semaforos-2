import multiprocessing
import random
import time

sem_corredor = None
sem_tocha = None
sem_pedra = None
sem_portas = None

tocha_pega = None
pedra_pega = None
portas = None


def init(sc, st, sp, sportas, t, p, portas_shared):
    global sem_corredor, sem_tocha, sem_pedra, sem_portas
    global tocha_pega, pedra_pega, portas

    sem_corredor = sc
    sem_tocha = st
    sem_pedra = sp
    sem_portas = sportas

    tocha_pega = t
    pedra_pega = p
    portas = portas_shared


def andar(id, distancia):
    print("Cavaleiro", id, "andando... posição:", distancia)
    time.sleep(0.05)


def cavaleiro(id):
    global tocha_pega, pedra_pega, portas
    velocidade = random.randint(2, 4)
    distancia = 0
    while distancia < 2000:
        with sem_corredor:
            distancia += velocidade * 50
            andar(id, distancia)
        
            if distancia >= 500 and not tocha_pega.value:
                with sem_tocha:
                    if not tocha_pega.value:
                        print("Cavaleiro", id, "pegou a tocha")
                        tocha_pega.value = id
                        velocidade += 2
                        
            if distancia >= 1500 and not pedra_pega.value:
                if tocha_pega.value != id:
                    with sem_pedra:
                        if not pedra_pega.value:
                            print("Cavaleiro", id, "pegou a pedra")
                            pedra_pega.value = id
                            velocidade += 2

    with sem_portas:
        opcoes = [p for p in portas if p != 0]
        escolha = random.choice(opcoes)
        for i in range(len(portas)):
            if portas[i] == escolha:
                portas[i] = 0
                break

        print("Cavaleiro", id, "escolheu a porta", escolha)
        if escolha == 1:
            print("Cavaleiro", id, "sobreviveu")
        else:
            print("Cavaleiro", id, "foi devorado")


def main():
    manager = multiprocessing.Manager()
    sem_corredor_local = multiprocessing.Semaphore(4)
    sem_tocha_local = multiprocessing.Semaphore(1)
    sem_pedra_local = multiprocessing.Semaphore(1)
    sem_portas_local = multiprocessing.Semaphore(1)

    tocha = multiprocessing.Value('i', 0)
    pedra = multiprocessing.Value('i', 0)

    portas_shared = manager.list([1, 2, 3, 4])

    cavaleiros = [0] * 4
    for i in range(4):
        cavaleiros[i] = i + 1

    with multiprocessing.Pool(processes=4,initializer=init,initargs=(sem_corredor_local,sem_tocha_local,sem_pedra_local,sem_portas_local,tocha,pedra,portas_shared)) as pool:
        pool.map(cavaleiro, cavaleiros)


if __name__ == "__main__":
    main()
