import os
atual=1
anterior=0
posterior=0
i=0
dir: str = ''
arq: str = ''

n=0


def fibo():
    global i
    global n
    global atual
    global anterior
    global posterior
    n=int(input("digite a quantidade de numeros de fibo que vc quer"))
    with open(os.path.join(dir, arq), 'w', encoding='utf-8') as file:
        for i in range(0, n):
            cadastro(file, anterior)
            posterior=atual+anterior
            anterior=atual
            atual=posterior
def cadastro(file, anterior):
    linha = str(anterior) + "\n"
    file.write(linha)

def ler_arquivo():
    with open(os.path.join(dir, arq), 'r', encoding='utf-8') as file:
        for linha in file:
            numero = int(linha.strip())
            if verificarimpares(numero)!=-1:
                print(numero)
            

def verificarimpares(numero):
    if numero%2 ==0:
        numero=-1
    else:
        print()
    return numero

def main():
    global dir, arq

    dir = 'c:/Temp/'
    arq = 'ex37.txt'

    os.makedirs(dir, exist_ok=True)
    os.chmod(dir, 0o744)
    fibo()
    ler_arquivo()
if __name__ == '__main__':
    main()    


    



