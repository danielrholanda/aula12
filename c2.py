class carro:
    def __init__(self, nome):
        self.nome = nome
    def acelerar(self):
        print(f'{self.nome} esta acelerando...')   
byd = carro('BYD')    
print('Nome : ',byd.nome)
byd.acelerar()