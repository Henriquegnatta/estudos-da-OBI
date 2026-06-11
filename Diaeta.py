alimento = input()

refeicao,calorias = alimento.split()
refeicao = int(refeicao)
calorias = int(calorias)
GOR = 0 
PRO= 0
CARB= 0
X = 0
J= 0
Z = 0
for i in range(refeicao):
    cal = input()
    PRO,GOR,CARB = cal.split()
    J = J + (int(PRO) * 4)+ (int(GOR)* 9)+ (int(CARB) * 4)
if(J<calorias):
    print(calorias - J)
else:
    print(J - calorias)
 