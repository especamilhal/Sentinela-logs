
tentativas_falhas = {}

with open("auth.log", "r") as arquivo:
    for linha in arquivo:
        partes = linha.strip().split()
        
        print(partes)
        
        ip = partes[2].split("=")[1]
        status = partes[4].split("=")[1]
        
        if status == "FAIL":
            if ip not in tentativas_falhas:
                tentativas_falhas[ip] = 1
            else:
                tentativas_falhas[ip] += 1
        
print("\nRESULTADO: ")
for ip, total in tentativas_falhas.items():
    print(f"IP {ip} teve {total} falhas. \nPossivel Brute Force!")