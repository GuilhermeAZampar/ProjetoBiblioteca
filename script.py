class Livro:
    #aqui usaremos de modelo para criar livros
    def __init__(self,nome,autor,quantidade):
        self.nome = nome
        self.autor = autor
        self.quantidade = quantidade


class Biiblioteca:
    def __init__(self):
        #tem um dicinario de livreos e um array de historico
        self.livros = {}
        self.historico = []
    
    def cadastrar_livro(self,nome,autor,quantidade):
        #recebe nome , autor e qtd se nome estiver retorna q ja existe caso nao adicionamos em livros 
        #nos add em livros usando nome come subdicionario usando classe livro como molde de criaçao
        if nome in self.livros:
            return f"Livro {nome} ja existe"
        
        self.livros[nome] = Livro(nome,autor,quantidade)
        return f"O {nome} do {autor} foi cadastrado com a quantidade {quantidade}"
    
    def listar_livro(self):
        # se nao estiver em, livros retorna que nao esta cadastrado
        #caso sim para cado livro sorteado , pega os valores e orde na por nome e imorime
        if not self.livros:
            print("nao ha livros cadastrados")
            return
        
        for livro in sorted(self.livros.values(), key=lambda x: x.nome ):
            print(f"O livro  {livro.nome} tem {livro.quantidade} disponiveis")


    def deletar_livro(self,nome):
        #recebe nome nao estiver em livros retorna que nao esta em livros 
        #se tiver pegamos o nome e excluimos
        if nome not in self.livros:
            return "Livro nao encotrado"
        
        del self.livros[nome]
        return f"O livro {nome} foi excluido com sucesso"
    
    def atualizar_livro(self,nome,nova_qtd):
        #recebe nome e qtd se nome nao estiver em livros retorna que nao encontrou
        #se tiver o nome.quatidade recebe nova qtd
        if nome not in self.livros:
            return "Livro nao encontrado"
        
        self.livros[nome].quantidade = nova_qtd
        return f"O {nome} agora tem a quantindade de {nova_qtd} pois voce atualizou"
    
  
    
    def emprestimo(self,nome,qtd):
        #recebe nome e qtd , se nome nao estiver em livros retorna livro nao cadastrado
        # se tiver pega q e ve se quantidade for maior ou igual a qtd 
        #vai -- na quantidade e vai apendiar em historioco o nome e qtd (()) pois é uma tupla 
        if nome not in self.livros:
            return f"Nao a esse livro cadasrtrado"
        
        livro = self.livros[nome]
        if livro.quantidade >= qtd:
            livro.quantidade-= qtd
            self.historico.append((nome,qtd))
            return f"O {nome} foi emprestado essa quantidade,  {qtd}  vezes "
        return "Livro indisponivel para emprestimo"
    
    def listar_emprestimo(self):
        # se nao tiver nada em historico retorna q nao tem registro
        # se tiver vai pega nome  e qtd de historico e imprimir
        if not  self.historico:
            return "Nao a registo de emprestimos"
        
        for nome,qtd in self.historico:
            print(f"O {nome} foi emprestado {qtd} vezes")
    


def menu():
    biblioteca = Biiblioteca()
    

    while True:
         print("\n===== MENU =====")
         print("1 - Adicionar livro")
         print("2 - Listar livros")
         print("3 - Remover livro")
         print("4 - Atualizar quantidade")
         print("5 - Realizar emprestimo")
         print("6 - Exibir historico")
         print("7 - Sair")

         try:
             opcao = int(input("Digite uma opcao: "))
         except ValueError:
             print("Digite um valor valido")

         if opcao == 1:
             nome = input("Digite o nome do livro: ")
             autor = input("Digite o nome do autor: ")
             qtd = int(input("Digite a quantidade de livros: "))
             print(biblioteca.cadastrar_livro(nome,autor,qtd))
         elif opcao == 2:
             biblioteca.listar_livro()
         elif opcao == 3:
             nome = input("Digite o nome do livro a ser excluido: ")
             biblioteca.deletar_livro(nome)
         elif opcao == 4:
              nome = input("Digite o nome do livro: ")
              nova_qtd = int(input("Digite a quantidade "))
              print(biblioteca.atualizar_livro(nome,nova_qtd))
         elif opcao == 5:
             nome = input("Digite o nome do livro: ")
             qtd = int(input("Digite a quantidade "))
             print(biblioteca.emprestimo(nome,qtd))
         elif opcao == 6:
             biblioteca.listar_emprestimo()
         elif opcao == 7:
             print("Saindo")
             break
         else:
             print("Digite uma opcao valida.")
             

menu()     

        
        
            
            
        
        
    


    

        
    
        

