"""
Agendamento de desligamento
Crie duas funções em python para agendar o desligamento do
computador em uma hora e meia hora.
"""

import os
#desligar o pc
#os.system("shutdown /s") #desliga o pc em 60 min
#os.system("shutdown /s /t 0") #desliga o pc imediatamente


#cancelar o desligamento
os.system("shutdown /a")

def turn_off_one_hour():
    os.system("shutdon /s /t 3600")
def turn_off_half_an_hour():
    os.system("shutdon /s /t 1800")

def cancel_shutdonw():
    os.system("shutdown /a")