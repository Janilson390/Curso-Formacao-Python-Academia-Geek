"""
import json
ret = json.dumps(['produto', {"PlayStation 4":("2TB", "Novo", "220V", 4500)}])
print(type(ret))
print(ret)
"""
import json

class Gato:
    def __init__(self, nome, raca):
        self.__nome = nome
        self.__raca = raca

    @property
    def  nome(self, nome):
        self.__nome = nome

    @nome.getter
    def nome(self):
        return self.__nome

    @property
    def  raca(self, raca):
        self.__raca = raca
    
    @raca.getter
    def raca(self):
        return self.__raca

if __name__ == "__main__":
    felix = Gato("Felix", "Vira-Lata")
    print(felix.__dict__)
    ret = json.dumps(felix.__dict__)
    print(ret)