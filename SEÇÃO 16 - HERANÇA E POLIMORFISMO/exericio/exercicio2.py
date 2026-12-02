from exercicio1 import Veiculo

class Carro(Veiculo):
    def __init__(self, marca, modelo, portas:int):
        super().__init__(marca, modelo)
        self.__portas = portas

    # Getters and Setters
    @property
    def portas(self, portas:int) -> None:
        self.__portas = portas

    @portas.getter
    def portas(self) -> int:
        return self.__portas

    #Methods
    def imprimir(self) -> str:
        return f"{super().imprimir()} com {int(self.__portas)} portas."

if __name__ == "__main__":
    carro1 = Carro("Byd", "dolphin mini", 2)

    print(carro1.imprimir())

