def taximetro(distancia):
    def calculaMult():
        if distancia < 5:
            return 1.2
        else:
            return 1
        
    multiplicador = calculaMult()
    largada = 3
    km_rodado = 2
    valor = (largada + distancia * km_rodado) * multiplicador
    return valor

distancia = eval(input("Informe a distância a ser percorrida em km: ")) #O input recebe como texto, como string, o eval converte para um número inteiro
pagamento = taximetro(distancia)
print(f'O valor a pagar é: R$ {pagamento:.2f}')
