while True:
    N = int(input())
    if N == 0:
        break #fim da entrada
    
    while True:
        linha = input() #lendo a permutação
        if linha == "0":
            print() #linha em branco entre blocos (não precisava, mas...)
            break
        
        perm = list(map(int, linha.split()))
        
        pilha = []
        atual = 1
        ok = True
        
        for vagao in perm:
            # empurra vagões até poder tirar o desejado
            while (not pilha or pilha[-1] != vagao) and atual <= N:
                pilha.append(atual)
                atual += 1
            
            # se o topo da pilha é o vagão desejado, tira
            if pilha and pilha[-1] == vagao:
                pilha.pop()
            else:
                ok = False
                break
        
        print("Yes" if ok else "No")
