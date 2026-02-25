import os


db_equipamentos = []

def limpar_tela():
    os.system('cls' if os.name == 'nt' else 'clear')

def cadastrar_equipamento():
    limpar_tela()
    print("--- CADASTRO DE EQUIPAMENTOS (IFMT/UNIVAG) ---")
    nome = input("Nome do Equipamento (ex: Monitor, Teclado): ")
    patrimonio = input("Número do Patrimônio: ")
    setor = input("Setor responsável: ")
    
    # Criando o registro
    equipamento = {
        "nome": nome,
        "patrimonio": patrimonio,
        "setor": setor
    }
    
    db_equipamentos.append(equipamento)
    print("\n✅ Equipamento cadastrado com sucesso!")
    input("\nPressione Enter para voltar ao menu...")

def listar_equipamentos():
    limpar_tela()
    print("--- LISTA DE EQUIPAMENTOS REGISTRADOS ---")
    if not db_equipamentos:
        print("Nenhum equipamento encontrado.")
    else:
        for i, eq in enumerate(db_equipamentos, 1):
            print(f"{i}. {eq['nome']} | Patrimônio: {eq['patrimonio']} | Setor: {eq['setor']}")
    
    input("\nPressione Enter para voltar ao menu...")

def menu_principal():
    while True:
        limpar_tela()
        print("=== SISTEMA DE SUPORTE TÉCNICO (IFMT/UNIVAG) ===")
        print("1. Cadastrar Novo Equipamento")
        print("2. Listar Equipamentos")
        print("3. Sair")
        opcao = input("\nEscolha uma opção: ")

        if opcao == '1':
            cadastrar_equipamento()
        elif opcao == '2':
            listar_equipamentos()
        elif opcao == '3':
            print("Saindo do sistema... Até logo!")
            break
        else:
            print("Opção inválida!")
            input("Pressione Enter para tentar novamente...")

if __name__ == "__main__":
    menu_principal()