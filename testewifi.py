#CEZAR AUGUSTO DA SILVA SERAFIM


from wifi_lib import conecta;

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
station = conecta("xxxxxx", "xxxxxx") # No primeiro campo digite o nome da sua rede Wifi, no segundo campo insira a senha do seu Wifi
THINGSPEAK_API_KEY = "xxxxxx" # Insira sua chave API do ThingSpeak
if not station.isconnected():
    print("Não conectado...")
else:
    print("Conectado...")
    print("Acessando site")
    response = urequests.get("xxxxxxx") #Insira alguma url para que possa ser acessada 
    print("Página acessada:")
    print(response.text)
    
    
    response.close() 
    station.disconnect()

