BRANCHS: Trabalhando em paralelo sem alterar o projeto



BRANCH



branch é uma linha independente de desenvolvimento dentro de um repositório Git.



Podemos imaginar o projeto como uma árvore:




             principal

                 │

                 ●

                 │

                 ●
                / \\

               /   \\

               ●     ●git 

       nova idéia  correção



A ramificação principal representa a linha principal de desenvolvimento. Quando criamos outra ramificação, podemos trabalhar nela sem alterar diretamente a principal.
git




git branch  <NOME DA BRANCH>:git Esse comando cria a ramificação, mas não nos coloca nela.


git checkout nome-da-branch: Para mudar para essa ramificação


Git branch: verificar as ramificações existentes



git push -u origin <NOME DA BRANCH>: enviá-lo ao repositório remoto




Como colocar a alteração na versão principal?


Git checkout main: voltar para a principal



git pull origin main: Atualiza a versão local



git merge <NOME DA BRANCH>:  mesclar a ramificação



git push -u origin main: Enviar a versão principal atualizada

