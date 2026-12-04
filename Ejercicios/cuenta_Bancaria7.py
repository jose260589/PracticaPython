class CuentaBancaria:
    def __init__(self, titular, saldo, activa=True):

        if saldo < 0:
            raise ValueError("El saldo inicial no puede ser negativo.")

        self.titular = titular
        self.__saldo = saldo
        self.activa = activa


    def depositar(self, monto):
       
        if monto > 0:
            if self.activa:
                self.__saldo += monto
            else:
                raise ValueError("La cuenta no está activa. No se puede realizar el depósito.")
        else:
            raise ValueError("El monto a depositar debe ser positivo.")

    def retirar(self, monto):
       
        if monto <= 0 or monto > self.__saldo:
            raise ValueError("Monto inválido o saldo insuficiente para el retiro.")

        self.__saldo -= monto
            

    def transferir(self, otra_cuenta, monto):
    #Se verifica que la cuenta esté activa y que el titular de la cuenta no sea el mismo que el de la otra cuenta antes de realizar la transferencia.
    #ademas de las validaciones anteriores de monto y saldo suficiente.
        if monto > 0 and monto <= self.__saldo and self.activa and otra_cuenta.activa and self is not otra_cuenta:
            self.retirar(monto)
            otra_cuenta.depositar(monto)
        else:
            raise ValueError("Monto inválido o saldo insuficiente para la transferencia.")

    def consultar_saldo(self):
        return self.__saldo


#Ejemplo de ejecucion
cuenta1 = CuentaBancaria("Carlos", 1000, activa=True)
cuenta2 = CuentaBancaria("Ana", 500, activa=True)

try:
    cuenta1.transferir(cuenta2, 400)
except ValueError as e:
    print("Error:", e)

print(cuenta1.consultar_saldo())
print(cuenta2.consultar_saldo())
