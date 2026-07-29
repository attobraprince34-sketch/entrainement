import pywifi
import time 

wifi = pywifi.PyWiFi()
iface = wifi.interfaces()[0]
iface.scan()
time.sleep(3)
for n in iface.scan_results():
    if n.signal>-50:
        q= "exellent"
    elif n.signal>-65:
        q = "Bien"
    elif n.signal>-75:
        q = "moyen"
    else:
        q = "faible"
    print(f"{n.ssid} -> {q}")