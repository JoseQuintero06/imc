
peso=float(input("ingrese su peso:"))
altura=float(input("ingrese su altura:"))
imc=peso/(altura**2)

if imc<18.5:

   print ("su IMC",imc, "es muy bajo")

if (imc >=18.5 and imc<=24.9):
   print ("su imc", imc, "es sano")
if (imc>=25 and imc<=29.9):
   print("su imc ", imc, "es sobrepeso")
else:
   print ("su imc", imc, "es obesidad")