import csv

# FUNÇÕES DE VALIDAÇÃO (MUITO ROBUSTAS, MAS COM LÓGICA SIMPLES)

def obter_opcao_binaria(mensagem):
    while True:
        entrada = input(mensagem)
        
        # Estrutura longa de IFs para aceitar maiúsculas e minúsculas
        if entrada == 'S':
            return True
        elif entrada == 's':
            return True
        elif entrada == 'N':
            return False
        elif entrada == 'n':
            return False
        else:
            print("ERRO: Você digitou uma letra errada. Por favor, digite apenas S ou N.")
            print("Vamos tentar de novo...")
            print("--------------------------------------------------")

def obter_numero_inteiro(mensagem, valor_minimo, valor_maximo):
    valido = False
    while valido == False:
        entrada = input(mensagem)
        
        # isnumeric() verifica se o que foi digitado são apenas números
        if entrada.isnumeric() == True:
            numero = int(entrada)
            
            # Verifica se o número está dentro do limite permitido
            if numero >= valor_minimo:
                if numero <= valor_maximo:
                    valido = True
                    return numero
                else:
                    print("ERRO: O número que você digitou é maior do que o permitido.")
                    print("--------------------------------------------------")
            else:
                print("ERRO: O número que você digitou é menor do que o permitido.")
                print("--------------------------------------------------")
        else:
            print("ERRO: Você digitou letras ou caracteres inválidos. Digite um número.")
            print("--------------------------------------------------")


# CLASSES DOS IMÓVEIS (SEM HERANÇA COMPLEXA, TUDO BEM EXPLICADINHO)

class Apartamento:
    def __init__(self):
        self.tipo = "Apartamento"
        self.valor_base = 700.00
        self.quartos = 1
        self.vaga_garagem = False
        self.possui_criancas = True

    def calcular_aluguel(self):
        valor_final = self.valor_base
        
        if self.quartos == 2:
            valor_final = valor_final + 200.00
            
        if self.vaga_garagem == True:
            valor_final = valor_final + 300.00
            
        if self.possui_criancas == False:
            # Calcula o desconto passo a passo (matemática básica)
            valor_desconto = (valor_final * 5) / 100
            valor_final = valor_final - valor_desconto
            
        return valor_final

class Casa:
    def __init__(self):
        self.tipo = "Casa"
        self.valor_base = 900.00
        self.quartos = 1
        self.vaga_garagem = False

    def calcular_aluguel(self):
        valor_final = self.valor_base
        
        if self.quartos == 2:
            valor_final = valor_final + 250.00
            
        if self.vaga_garagem == True:
            valor_final = valor_final + 300.00
            
        return valor_final

class Estudio:
    def __init__(self):
        self.tipo = "Estúdio"
        self.valor_base = 1200.00
        self.tem_estacionamento = False
        self.vagas_totais = 0

    def calcular_aluguel(self):
        valor_final = self.valor_base
        
        if self.tem_estacionamento == True:
            # O pacote de estacionamento
            valor_final = valor_final + 250.00
            
            # Se a pessoa quiser mais de 2 vagas
            if self.vagas_totais > 2:
                vagas_extras = self.vagas_totais - 2
                custo_das_vagas_extras = vagas_extras * 60.00
                valor_final = valor_final + custo_das_vagas_extras
                
        return valor_final

# LÓGICA PRINCIPAL (MENU E INTERAÇÃO COM O USUÁRIO)

def iniciar_programa():
    print("==================================================")
    print("        SISTEMA DA IMOBILIÁRIA R.M")
    print("==================================================")
    print("Qual é o tipo de imóvel que você quer alugar?")
    print("1 - Apartamento")
    print("2 - Casa")
    print("3 - Estúdio")
    
    opcao = obter_numero_inteiro("Digite o número da sua escolha (1, 2 ou 3): ", 1, 3)
    
    meu_imovel = None
    
    # Muitos IFs para decidir o caminho
    if opcao == 1:
        meu_imovel = Apartamento()
        
        print("\n--- Detalhes do Apartamento ---")
        meu_imovel.quartos = obter_numero_inteiro("Quantos quartos? (Digite 1 ou 2): ", 1, 2)
        meu_imovel.possui_criancas = obter_opcao_binaria("Você tem crianças? (S/N): ")
        meu_imovel.vaga_garagem = obter_opcao_binaria("Quer vaga de garagem? (S/N): ")
        
    elif opcao == 2:
        meu_imovel = Casa()
        
        print("\n--- Detalhes da Casa ---")
        meu_imovel.quartos = obter_numero_inteiro("Quantos quartos? (Digite 1 ou 2): ", 1, 2)
        meu_imovel.vaga_garagem = obter_opcao_binaria("Quer vaga de garagem? (S/N): ")
        
    elif opcao == 3:
        meu_imovel = Estudio()
        
        print("\n--- Detalhes do Estúdio ---")
        meu_imovel.tem_estacionamento = obter_opcao_binaria("Quer pacote de estacionamento? (S/N): ")
        
        if meu_imovel.tem_estacionamento == True:
            print("Aviso: O pacote de R$ 250,00 já inclui até 2 vagas.")
            meu_imovel.vagas_totais = obter_numero_inteiro("Quantas vagas você vai querer no total? (Digite de 1 a 10): ", 1, 10)

    # CÁLCULO DO CONTRATO

    print("\n--- Pagamento do Contrato ---")
    print("O valor do contrato imobiliário é fixo em R$ 2000,00.")
    quantidade_parcelas = obter_numero_inteiro("Em quantas vezes você quer parcelar o contrato? (Digite de 1 a 5): ", 1, 5)
    
    # RESULTADOS

    aluguel_mensal = meu_imovel.calcular_aluguel()
    valor_total_contrato = 2000.00
    valor_de_cada_parcela = valor_total_contrato / quantidade_parcelas
    
    print("\n==================================================")
    print("                RESULTADO FINAL")
    print("==================================================")
    print("Imóvel escolhido: " + meu_imovel.tipo)
    print("Valor do aluguel por mês: R$ " + str(aluguel_mensal))
    print("Valor da parcela do contrato: R$ " + str(valor_de_cada_parcela) + " (em " + str(quantidade_parcelas) + " vezes)")
    print("==================================================")
    
    # GERAR ARQUIVO CSV NO MODO MAIS SIMPLES POSSÍVEL

    print("\nGerando o arquivo CSV com os 12 meses do ano...")
    
    arquivo = open("orcamento_aluguel.csv", "w", newline="", encoding="utf-8")
    escritor = csv.writer(arquivo, delimiter=";")
    
    # Escreve a primeira linha do arquivo (cabeçalho)
    escritor.writerow(["Mes", "Aluguel", "Parcela do Contrato", "Total a Pagar no Mes"])
    
    # Laço de repetição para os 12 meses
    mes_atual = 1
    while mes_atual <= 12:
        
        # Verifica se o mês atual ainda tem parcela do contrato para pagar
        if mes_atual <= quantidade_parcelas:
            contrato_deste_mes = valor_de_cada_parcela
        else:
            contrato_deste_mes = 0.00
            
        total_do_mes = aluguel_mensal + contrato_deste_mes
        
        # Escreve a linha no arquivo
        linha = ["Mês " + str(mes_atual), str(aluguel_mensal), str(contrato_deste_mes), str(total_do_mes)]
        escritor.writerow(linha)
        
        # Passa para o próximo mês
        mes_atual = mes_atual + 1
        
    arquivo.close()
    
    print("Arquivo 'orcamento_aluguel.csv' foi criado com sucesso!")
    print("Fim do programa.")

# Inicia o programa
iniciar_programa()