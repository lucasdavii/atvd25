# Crie um programa que pergunte a quantidade de um produto em estoque. 
# Se for igual a 0, exiba “Produto esgotado.” 
# Se for até 5, exiba “Estoque baixo.” Caso contrário, exiba “Estoque normal.”
produto =(input("diga o nome do produto que deseja:"))
qntd =float(input("qual quantidade desse produto no estoque?:"))
if qntd == 0:
    print("produto esgotado.")
elif qntd ==int<=5:
    print("estoque baixo")
else:
    print("estoque normal") 



