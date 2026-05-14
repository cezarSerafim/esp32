# Nome: Cezar Augusto da Silva Serafim


import dht
import machine
import time
import network
import urequests
from wifi_lib import conecta # <--- Puxando a função do arquivo que você salvou na placa!

# ==========================================
# 1. Configurações de Rede e ThingSpeak
# ==========================================
SSID = "xxxxxx" #Digite o nome da sua rede Wifi 
PASSWORD = "xxxxxx" #Digite sua senha do seu Wifi
THINGSPEAK_API_KEY = "xxxxxx" # Insira sua chave API do ThingSpeak aqui

print("Conectando ao Wi-Fi...")
station = conecta(SSID, PASSWORD)

if not station.isconnected():
    print("Falha na conexão. Verifique o SSID e a senha da rede.")
else:
    print("Conectado com sucesso! IP:", station.ifconfig()[0])

    # ==========================================
    # 2. Configurações de Hardware (Pinos)
    # ==========================================
    d = dht.DHT11(machine.Pin(4))
    rele = machine.Pin(5, machine.Pin.OUT) 

    # ==========================================
    # 3. Loop Principal
    # ==========================================
    while True:
        try:
            d.measure()
            temp = d.temperature()
            umid = d.humidity()
            print("Temp={}°C Umid={}%".format(temp, umid))

            if temp > 31 or umid > 70:
                rele.value(1) 
                print("Status: Relé LIGADO")
            else:
                rele.value(0) 
                print("Status: Relé DESLIGADO")

            print("Enviando dados para o ThingSpeak...")
            url = "https://api.thingspeak.com/update?api_key={}&field1={}&field2={}".format(THINGSPEAK_API_KEY, temp, umid)
            
            resposta = urequests.get(url)
            resposta.close() 
            print("Dados enviados com sucesso!\n")

            time.sleep(15)

        except OSError as e:
            print("Falha na leitura do sensor:", e)
            time.sleep(2)
        except Exception as e:
            print("Erro de comunicação ou internet:", e)
            time.sleep(15)
