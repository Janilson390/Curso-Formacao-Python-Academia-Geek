class Veiculo:
    def __init__(self, marca:str, modelo:str):
        self.__marca = marca
        self.__modelo = modelo

    #Getters e Setters
    @property
    def marca(self, marca:str) -> None:
        self.__marca = marca

    @marca.getter
    def marca(self) -> str:
        return self.__marca

    @property
    def modelo(self, modelo:str) -> None:
        self.__modelo = modelo

    @modelo.getter
    def modelo(self) -> str: 
        return self.__modelo

    # Methods
    def imprimir(self) -> str:
        return f"Veiculo da Marca {self.marca}, Modelo {self.__modelo}"
        

if __name__ == "__main__":
    veiculo1 = Veiculo("BYD", "Dolphin Mini")

    print(veiculo1.imprimir())