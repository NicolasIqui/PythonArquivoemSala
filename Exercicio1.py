import os
dir: str = ''
arq: str = ''

def calculo():
    with open(os.path.join(dir, arq), 'w', encoding='utf-8') as file:
        for i in range(10, 150):
            j = i * i
            cadastro(file, j)
    
       
def cadastro(file, j):
    linha = str(j) + "\n"
    file.write(linha)


def main():
    global dir, arq

    dir = 'c:/Temp/'
    arq = 'ex31.txt'

    os.makedirs(dir, exist_ok=True)
    os.chmod(dir, 0o744)
    calculo()

if __name__ == '__main__':
    main()    


    
