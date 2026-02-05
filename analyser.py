
tentativas_falhas = {}

# Abre o arquivo e faz a leitura linha por linha
with open("auth.log", "r") as arquivo:
    for linha in arquivo:
        partes = linha.strip().split()
        
        # Guarda a posição e o índice de ip e status dos logs
        ip = partes[2].split("=")[1]
        status = partes[4].split("=")[1]
        
        # Caso o mesmo ip tente acessar mais de uma vez, sinal de Brute Force
        if status == "FAIL":
            if ip not in tentativas_falhas:
                tentativas_falhas[ip] = 1
            else:
                tentativas_falhas[ip] += 1
        
print("\nRESULTADO: ")
for ip, total in tentativas_falhas.items():
    print(f"IP {ip} teve {total} falhas. \nPossivel Brute Force!")