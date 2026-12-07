
'''
Ich habe die Stack Methode verwendet und Last in First out Methode. Ein Stack für die Zahlen und ein Stack für die Operatoren .
Die Funktion berechne() nimmt die obersten Zahlen aus dem Stack term und die oberste Operatoren aus dem Stack operator mit Hilfe von der pop String Funktion
Die Zeile zahl = zahl * 10 + int(term[i]) wird verwendet um mehrstelige Zahlen zusammenzusetzen, da der Term Zeichen für Zeichen gelesen wird.
Wenn die Zahlen und Operatoren ein Ergebnis liefern , wird das Ergebnis in zahlen_stack eingespeichert

'''








def termrechner(term):
    term = term.replace(" ", "")

    zahlen_stack = []
    operator_stack = []

    def berechne():
        zahl1 = zahlen_stack.pop()
        zahl2 = zahlen_stack.pop()
        operator = operator_stack.pop()
        #print("Berechne: ", zahl2, operator, zahl1)

        if operator == '+':
            zahlen_stack.append(zahl2 + zahl1)
        elif operator == '-':
            zahlen_stack.append(zahl2 - zahl1)
        elif operator == '*':
            zahlen_stack.append(zahl2 * zahl1)
        elif operator == '/':
            if zahl2 == 0:
                print("Division durch 0")
                return
            zahlen_stack.append(zahl2/zahl1)


    i = 0
    while i < len(term):
        zeichen = term[i]
        #print("zeichen::", zeichen, "Zahlen:", zahlen_stack, "Operatoren:", operator_stack)

        if zeichen.isdigit():
            zahl = 0
            while i < len(term) and term[i].isdigit():
                #print(zahl, end=" ; ")
                zahl = zahl * 10 + int(term[i])
                #print(zahl)
                i += 1
            zahlen_stack.append(zahl)
            continue

        elif zeichen in "+-*/":
            # Berechne erstmal */ bevor +- zum stack hinzugefügt wird
            while operator_stack and operator_stack[-1] in "*/" and zeichen in "+-":
                berechne()
            operator_stack.append(zeichen)
        
        elif zeichen == "(":
            operator_stack.append(zeichen)
        
        elif zeichen == ")":
            while operator_stack and operator_stack[-1] != "(":
                berechne()
            if operator_stack and operator_stack[-1] == '(':
                operator_stack.pop()
            else:
                print("Klammerfehler")
                return
        i += 1

    while operator_stack:
        berechne()

    if len(zahlen_stack) != 1:
        print("Term nicht richtig")
    #print("Zahlen:", zahlen_stack, "Operatoren:", operator_stack)
    return zahlen_stack[0]

    
  
# Hauptprogramm
if __name__ == "__main__":
    print("Die leere Eingabe beendet das Programm")
    term = input("Geben Sie den zu berechnenden Term ein:\n")
    while not term == "":
        print(termrechner(term))
        term = input("Geben Sie den zu berechnenden Term ein:\n")
