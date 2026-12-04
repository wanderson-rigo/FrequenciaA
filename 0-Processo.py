import subprocess
import sys
import time

# Lista dos seus scripts na ordem exata de execução.
um = "1-ApagarHistoricosAntigos.py"
dois = "2-ExtraiDiariosDoSIGAA_CCO.py"
tres = "3-MoverHistoricos.py"
quatro = "4-ExtrairFaltasDosPDFs.py"
cinco = "5-Delete_upload_to_supabase.py"

# só executar alguns desejáveis
scripts = [ quatro, cinco ]

for script in scripts:
    print(f"\n--- Iniciando: {script} ---")
    inicio = time.time()
    
    try:
        # check=True faz o Python disparar um erro se o script falhar
        subprocess.run([sys.executable, script], check=True)
        
        fim = time.time()
        print(f"--- Sucesso: {script} finalizado em {fim - inicio:.2f}s ---")

        '''
        # se y continuar para o próximo script
        choice = input("Pressione 'y' para continuar para o próximo script ou qualquer outra tecla para sair: ")
        if choice.lower() != 'y':
            print("Interrompendo a sequência de scripts.")
            sys.exit(0)
        '''
        
    except subprocess.CalledProcessError as e:
        print(f"\n[ERRO FATA] O {script} falhou. Interrompendo a sequência.")
        sys.exit(1)

print("\nProcesso completo executado com sucesso!")