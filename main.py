import random

class Academia:
    def __init__(self):
        self.halteres = [h for h in range(10, 36, 2)] 
        self.suporte = {}
        self.reiniciar_dia()

    def reiniciar_dia(self):
        self.suporte = {f'{h}kg': h for h in self.halteres}

    def listar_halteres_disponiveis(self):
        return [h for h in self.suporte.values() if h != 0]
    
    def pegar_halteres(self, peso):
        for chave, valor in self.suporte.items():
            if valor == peso:
                self.suporte[chave] = 0
                return peso
        
        return None
    
    def guardar_halteres(self, peso, posicao):
        if posicao in self.suporte:
            self.suporte[posicao] = peso
            return True
        else:
            return False

    def calcular_desorganizacao(self):
        itens_corretos = 0
        for chave, valor in self.suporte.items():
            if valor != 0: 
                peso_esperado = int(chave.replace('kg', ''))
                if valor == peso_esperado:
                    itens_corretos += 1
        
        total_preenchidos = sum(1 for v in self.suporte.values() if v != 0)
        
        if total_preenchidos == 0:
            return "organizado"
        
        desorganizacao = ((total_preenchidos - itens_corretos) / total_preenchidos) * 100
        return f"{desorganizacao:.2f}%"
    
class Pessoa:
    def __init__(self, tipo: str, academia):
        self.tipo = tipo.lower()
        self.academia = academia
        self.peso = 0

    def iniciar_exercicio(self):
        pesos_disponiveis = self.academia.listar_halteres_disponiveis()
        if not pesos_disponiveis:
            print("Não há halteres disponíveis!")
            return False
        
        self.peso = random.choice(pesos_disponiveis)
        self.academia.pegar_halteres(self.peso)
        return True

    def finalizar_exercicio(self):
        if self.peso == 0:
            return
        
        espacos_vazios = [chave for chave, valor in self.academia.suporte.items() if valor == 0]

        if not espacos_vazios:
            return

        if self.tipo == "organizado":
            posicao_correta = f"{self.peso}kg"
            
            if posicao_correta in espacos_vazios:
                self.academia.guardar_halteres(self.peso, posicao_correta)
            else:
                posicao_aleatoria = random.choice(espacos_vazios)
                self.academia.guardar_halteres(self.peso, posicao_aleatoria)

        elif self.tipo == "desorganizado":
            posicao = random.choice(espacos_vazios)
            self.academia.guardar_halteres(self.peso, posicao)

        else:
            print("Tipo de pessoa desconhecido. Não foi possível guardar os halteres.")
            
        self.peso = 0

# Exemplo de uso
# Temos 10 pessoas organizadas e 1 pessoa desorganizada 

academia = Academia()

pessoas = [Pessoa("organizado", academia) for i in range(10)]
pessoas += [Pessoa("desorganizado", academia) for i in range(1)]

random.shuffle(pessoas) 

lista_caos = []

print("\nSimulando 30 dias de academia...")

for dia in range(30):

    academia.reiniciar_dia()

    for i in range(10):
        random.shuffle(pessoas)

        for pessoa in pessoas:
            pessoa.iniciar_exercicio()

        for pessoa in pessoas:
            pessoa.finalizar_exercicio()
    
    lista_caos += [academia.calcular_desorganizacao()]

print("")
print("="*50)
print(f"\nResultados dos 30 dias:\n")
print(lista_caos)