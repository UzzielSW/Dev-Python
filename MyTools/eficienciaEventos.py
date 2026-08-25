## esto es para determinar la eficiencia de los eventos segun los beneficios que te otorgan y la cantidad de esfuerzo que debes aplicar.

class Pers(object):

    def __init__(self, na, sc):
        self.tipo = na
        self.score = sc
        self.bosses = []

    def informacion(self):
        print(f"{self.tipo}  score: {self.score}")
        self.porcentajes()
        self.eficiencia()

    def totalBosses(self):
        total = 0
        if len(self.bosses): #mientras aya elementos
            for i in self.bosses:
                total += i
        return total


    def porcentajes(self):
        total = self.totalBosses()
        porcent = 0

        print("\nPorcentajes:")
        for i in self.bosses:
            porcent = (i / total) * 100

            print(f"[{i}]---[{porcent:.1f}%]")


    def eficiencia(self):
        total = self.totalBosses()
        promedio = total / len(self.bosses)

        # print(f"t:{total}")
        # print(f"p:{promedio}")
        if len(self.bosses) >= 4: # si es de 4 o mas bosses
            efic = ((self.bosses[-1] + self.bosses[-2]) / promedio) * 100

            print("\nEficiencia: ", end='')
            if 0 < efic and efic < 70:
                print(f"Mala => [{efic:.2f}%]")

            elif 70 <= efic:
                print(f"Buena => [{efic:.2f}%]")

        else: # si son 3 o menos
            efic = (self.bosses[-1] / promedio) * 100

            print("eficiencia: ", end='')
            if 0 < efic and efic < 40:
                print(f"Mala -> [{efic:.2f}]")

            elif 40 <= efic and efic < 70:
                print(f"Regular -> [{efic:.2f}]")

            elif 70 <= efic:
                print(f"Excelente -> [{efic:.2f}]")

def main():
    # p1 = Pers("rogue", 6896)
    # p1.bosses = [411, 386, 260, 9, 10]
    # p1.informacion()

    # p2 = Pers("mago", 7400)
    # p2.bosses = [386, 392, 293, 17, 12]
    # p2.informacion()

    p3 = Pers("war", 4028)
    p3.bosses = [19, 42, 59, 26]
    p3.informacion()

if __name__ == "__main__":
    main()