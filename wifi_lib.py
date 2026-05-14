#CEZAR AUGUSTO DA SILVA SERAFIM


def conecta(ssid, senha):
    import network
    import time
    station = network.WLAN(network.STA_IF)
    station.active(True)
    station.connect(ssid, senha)
    for t in range(50):
        if station.isconnected():
            break
        time.sleep(0.1)
    return station  

import urequests

print("Conectando...")
station = conecta("xxxx", "xxxx") #No primeiro campo digite o nome da sua rede Wifi e no segundo campo insira sua senha da rede Wifi
if not station.isconnected():
    print("Não conectado...")
else:
    print("Conectado...")
    print("Acessando site")
    response = urequests.get("xxxxxxx") #insira alguma URL que possa ser acessada
    print("Página acessada:")
    print(response.text)
    
    
    response.close() 
    station.disconnect()
