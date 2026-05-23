print("Seja muito bem vindo ao Quiz do Arthur!")
usuario = input("Quer começar? (S/N)")

pontos = 0

if usuario != "S":
    quit()
    
else:
    print("Começando....")
    print("******************************************************") 
    print("1: Qual país sediou a primeira Copa do Mundo de futebol? \n (A)Brasil \n(B)Uruguai \n(C)Argentina \n(D)Itália \n")
   
    resposta = input("ALTERNATIVA:")
    
    if resposta == "B":
        print ("CORRETO!")
        pontos = pontos +1
    else:
        print ("INCORRETO!")  
        
    print("******************************************************") 
    print("2: Qual jogador é conhecido como Rei do Futebol? \n (A)Maradona \n(B)Lionel Messi \n(C)Pelé \n(D)Zico \n")
   
    resposta = input("ALTERNATIVA:")
    
    if resposta == "C":
        print ("CORRETO!")
        pontos = pontos +1
    else:
        print ("INCORRETO!")      
        
    print("******************************************************") 
    print("3: Em que ano foi disputada a primeira edição da Liga dos Campeões da UEFA? \n (A)1950 \n(B)1960 \n(C)1955 \n(D)1970 \n")
   
    resposta = input("ALTERNATIVA:")
    
    if resposta == "C":
        print ("CORRETO!")
        pontos = pontos +1
    else:
        print ("INCORRETO!")     
    
    print("******************************************************") 
    print("4: Qual time tem o maior número de títulos do Campeonato Brasileiro? \n (A)Palmeiras \n(B)Flamengo \n(C)Corinthianslé \n(D)ZSão Pauloico \n")
   
    resposta = input("ALTERNATIVA:")
    
    if resposta == "A":
        print ("CORRETO!")
        pontos = pontos +1
    else:
        print ("INCORRETO!")    
    
    print("******************************************************") 
    print("5: Quem foi o artilheiro da Copa do Mundo de 2018? \n (A)Lionel Messi \n(B)Harry Kane \n(C)Antoine Griezmann \n(D)Cristiano Ronaldo \n")
   
    resposta = input("ALTERNATIVA:")
    
    if resposta == "B":
        print ("CORRETO!")
        pontos = pontos +1
        print(f"QUIZ ACABOU, PONTUAÇÃO: {pontos} /5")
    else:
        print ("INCORRETO!")       
        print(f"QUIZ ACABOU, PONTUAÇÃO: {pontos} /5")