

print("ESCOLHA ENTRE FILMES OU SERIES: ")

print("1 - Filmes")
print("2 - Series")

escolha_filme_serie=input("")

if escolha_filme_serie == ("1"):
    print("VOCÊ ESCOLHEU FILMES")
    print("AGORA ESCOLHA UM FILME: ")
    print("1 - Interestelar")
    print("2 - Senhor dos aneis")
    print("3 - Star wars")
    print("4 - Guardiões da galaxia")

    escolha_filmes=input("")

    if escolha_filmes == ("1"):
        print("VOCÊ ESCOLHEU O FILME INTERESTELAR: ")
        print("\n")

        print('Em um futuro distópico, um grupo de astronautas ' \
        'viaja por um buraco de minhoca em busca de um novo planeta' \
        ' para a humanidade, enfrentando\n desafios no espaço e lidando' \
        ' com as complexidades do tempo e da gravidade.' \
        ' A frase mais icônica do \n filme é "O amor é a única coisa que ' \
        'somos capazes de perceber que transcende as dimensões do tempo ' \
        'e do espaço." ')
    
    elif escolha_filmes == ("2"):
        print("VOCÊ ESCOLHEU O FILME SENHOR DOS ANEIS: ")
        print("\n")

        print('O filme (ou trilogia de filmes) O Senhor dos Anéis'\
               ' conta a história da missão de um jovem hobbit,'\
               ' Frodo Bolseiro, de destruir um poderoso e maligno'\
               ' Anel, a única coisa que impede o vilão Sauron de '\
              ' dominar toda a Terra-média. A frase mais icônica de '\
              ' O Senhor dos Anéis é "You shall not pass!" '\
                ' (Você não vai passar!), dita por Gandalf '\
                 ' para impedir a passagem de um Balrog em Moria.')
    
    elif escolha_filmes == ("3"):
        print("VOCÊ ESCOLHEU O FILME STAR WARS: ")
        print("\n")

        print('Star Wars é uma saga épica de ficção '\
              'científica sobre uma rebelião contra um '\
              'regime galáctico opressor, com o jovem Luke'\
               ' Skywalker descobrindo seu destino como Jedi'\
               ' para lutar contra o Império. A frase mais'\
               ' icônica do filme é "Que a Força esteja com você"'\
                ',um desejo de sorte e para que a energia mística '\
                    'da galáxia esteja ao lado de alguém. ')
    
    elif escolha_filmes == ("4"):
        print("VOCÊ ESCOLHEU O FILME GUARDIÕES DA GALAXIA: ")
        print("\n")

        print('O filme "Guardiões da Galáxia" conta a história de Peter Quill'\
              ', um aventureiro espacial que se une a um grupo improvável de '\
              'desajustados – Rocket, Groot, Gamora e Drax – para impedir um vilão '\
              'poderoso de destruir a galáxia com um artefato cósmico. '\
              'Uma frase marcante é: "Eu sou Groot", dita por Groot em várias '\
               ' situações importantes. ')

elif escolha_filme_serie == ("2"):
    print("VOCÊ ESCOLHEU SERIES")

    print("AGORA ESCOLHA UMA SERIE: ")

    print("1 - Game of thrones")
    print("2 - breaking bad")
    print("3 - The walking dead")
    print("4 - Dark")

    escolha_series=input("")

    if escolha_series == ("1"):
        print("VOCÊ ESCOLHEU A SERIE GAME OF THRONES: ")
        print("\n")

        print('Game of Thrones é uma série sobre a luta'\
               ' pelo poder entre famílias nobres, dragões'\
               ' e o perigo sobrenatural do inverno, culminando'\
               ' na guerra para proteger o continente. Uma frase '\
              'icônica é: “Quando se joga o jogo dos tronos, ganha-se '\
              'ou morre. Não existe meio-termo”. ')
    
    elif escolha_series == ("2"):
        print("VOCÊ ESCOLHEU A SERIE BREAKING BAD: ")
        print("\n")

        print('Breaking Bad é sobre um professor de química, ' \
        'Walter White, que se une a um ex-aluno para produzir e ' \
        'vender metanfetamina de alta qualidade após ser diagnosticado com câncer,' \
        ' transformando-se gradualmente em um criminoso implacável. ' \
        'Uma frase icônica da série é "Eu sou o perigo", de Walter White, ' \
        'refletindo sua mudança radical e o poder que ele alcança no mundo do crime. ')
    
    elif escolha_series == ("3"):
        print("VOCÊ ESCOLHEU A SERIE THE WALKIN DEAD: ")
        print("\n")

        print('A série The Walking Dead segue um grupo ' \
        'de sobreviventes liderados por Rick Grimes em um ' \
        'mundo pós-apocalíptico dominado por zumbis, ' \
        'que lutam não apenas contra os mortos-vivos, ' \
        'mas também contra outros humanos. Uma frase icônica ' \
        'da série é de Hershel: ' \
        '"Você dá um passo para fora e arrisca sua vida... você só' \
        ' pode escolher por aquilo pelo que está se arriscando ')
    
    elif escolha_series == ("4"):
        print("VOCÊ ESCOLHEU A SERIE DARK: ")
        print("\n")

        print('A série Dark é um drama de ficção científica ' \
        'sobre as conexões entre quatro famílias em uma pequena ' \
        'cidade alemã, que desvendam um complexo mistério envolvendo ' \
        'viagens no tempo, o desaparecimento de crianças e segredos intergeracionais.' \
        'Uma frase que resume a série é: "A pergunta não é quando, mas de que mundo"')