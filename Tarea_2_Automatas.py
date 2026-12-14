import string

az = set(string.ascii_lowercase)
CeNu = set(string.digits)
UnNu = set("123456789")

#Automata Finito Deterministico
class AUTOMATA:
    def __init__(self, transicion, inicial, fin):
        self.transicion = transicion
        self.inicial = inicial
        self.fin = fin

    #Este es el metodo que revisa simbolo por simbolo si es parte del automata
    def bien(self, y):
        estado = self.inicial
        for Simbolo in y:
            if (estado, Simbolo) not in self.transicion:
                return False
            estado = self.transicion[(estado, Simbolo)]
        return estado in self.fin

T = {}
#Metodo que crea una transicion para el AFD
def AFD(estado, Simbolo, x):
    for z in Simbolo:
        T[(estado, z)] = x

AFD("s0", CeNu, "s1")
AFD("s1", CeNu, "s2")
AFD("s1", az, "s3")
AFD("s2", az, "s3")
AFD("s3", az, "s3")

Automata1 = AUTOMATA(T, "s0", {"s1", "s2", "s3"})



#Maquina de turing
class Maquina_De_Turing:
    # transicion: (estado, simbolo) -> (escribe, movimiento, nuevo_estado)
    def __init__(self, transicion, inicial, finales, blanco="#"):
        self.transicion = transicion
        self.inicial = inicial
        self.finales = finales
        self.blanco = blanco


    #Metodo que hace que se "inicie" la maquina de turing y se decodifiquen los mensajes
    def ejecutar(self, cadena, limite=10000):
        
        #Se genera la cinta
        b = self.blanco
        cinta = [b]*10 + list(cadena) + [b]*10
        pos = 10
        estado = self.inicial
        paso = 0

        while estado not in self.finales:
            if paso > limite:
                return None, "Demasiados pasos"

            leido = cinta[pos]
            if (estado, leido) not in self.transicion:
                return None, f"Sin transicion para ({estado}, {leido})"

            escribe, mov, nuevo = self.transicion[(estado, leido)]
            if callable(escribe):
                escribe = escribe(leido)
            elif escribe is None:
                escribe = leido

            paso += 1
            if escribe != leido:
                cinta[pos] = escribe

            if mov == "R":
                pos += 1
            elif mov == "L":
                pos -= 1
            estado = nuevo

        return "".join(cinta), None


#Metodo que devuelve la letra anterior
def prev(c):
    return "z" if c == "a" else chr(ord(c) - 1)

#Metodo que devuelve el digito anterior
def menos1(d):
    return str(int(d) - 1)

TM = {}
#Metodo que crea una transicion para la maquina de Turing
def Transicion(estado, simbolos, escribe, mov, nuevo):
    for s in simbolos:
        TM[(estado, s)] = (escribe, mov, nuevo)


Transicion("q0", CeNu, None, "R", "q1")

Transicion("q1", UnNu, menos1, "R", "q2")
Transicion("q1", az | {"#"}, None, "L", "q6")
Transicion("q1", "0", None, "L", "q4")

Transicion("q2", az, prev, "R", "q2")
Transicion("q2", "#", None, "L", "q3")

Transicion("q3", CeNu | az, None, "L", "q3")
Transicion("q3", "#", None, "R", "q0")

Transicion("q4", UnNu, menos1, "R", "q5")
Transicion("q4", "0", "#", "R", "q7")

Transicion("q5", "0", "9", "R", "q2")

Transicion("q6", UnNu, menos1, "R", "q2")
Transicion("q6", "0", "#", "S", "qF")

Transicion("q7", "0", "#", "S", "qF")

MT = Maquina_De_Turing(TM, "q0", {"qF"})


#Crea el menu
while True:
    print("\nMaquina de Cifrado Cesar :D")
    print("1. Ingresar cadena y descifrar")
    print("2. Salir")
    op = input("Opcion: ").strip()

    if op == "1":
        texto = input("Cifrado: ").strip()
        if not Automata1.bien(texto):
            print("La cadena NO pertenece al lenguaje de entrada.")
            continue
        print("La cadena SI pertenece al lenguaje de entrada.")

        cinta_final, error = MT.ejecutar(texto, limite=100000)
        if error:
            print("Error en la Maquina de Turing:", error)
            continue

        print("\nCinta inicial :", "##########" + texto + "##########")
        print("Cinta final   :", cinta_final)
        print("Texto:", cinta_final.strip("#"))

    elif op == "2":
        break
    else:
        print("Opcion invalida.")