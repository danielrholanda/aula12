class animal:
    def __init__(self, nome,peso,idade):
        self.nome = nome
        self.peso = peso
        self.idade = idade
    def comer(self):
      print(f'{self.nome} esta comendo...')    
a1 = animal('girafa','500','10') 
a2 = animal('gato','3','3')
a3 = animal('leao','200','8')
    
    
print ('Animal 1 : ',a1.nome,', ' 'peso: ',a1.peso,', ' 'Idade: ',a1.idade)
print ('Animal 2 : ',a2.nome,', ' 'peso: ',a2.peso,', ' 'Idade: ',a2.idade)
print ('Animal 1 : ',a3.nome,', ' 'peso: ',a3.peso,', ' 'Idade: ',a3.idade)
a1.comer()