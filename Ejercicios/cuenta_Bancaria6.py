class CuentaBancaria:
    def __init__(self, titular, saldo):

        if saldo < 0:
            raise ValueError("El saldo inicial no puede ser negativo.")


        self.titular = titular
        self.__saldo = saldo

    def depositar(self, monto):
       
        if monto > 0:
            self.__saldo += monto

    def retirar(self, monto):
       
        if monto <= 0 or monto > self.__saldo:
            raise ValueError("Monto inválido o saldo insuficiente para el retiro.")

        self.__saldo -= monto
            

    def transferir(self, otra_cuenta, monto):
    
        if monto > 0 and monto <= self.__saldo:
            self.retirar(monto)
            otra_cuenta.depositar(monto)
        else:
            raise ValueError("Monto inválido o saldo insuficiente para la transferencia.")

    def consultar_saldo(self):
        return self.__saldo


#Ejemplo de ejecucion
cuenta = CuentaBancaria("Carlos", 1000)

try:
    cuenta.retirar(1500)
except ValueError as e:
    print("Error:", e)

print(cuenta.consultar_saldo())
