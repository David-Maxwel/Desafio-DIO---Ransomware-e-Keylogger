# Desafio-DIO---Ransomware-e-Keylogger
Entrega de projeto de Ransomware e keylogger feitos em python.

Este desafio é dividido em dois projetos, o primeiro é a criação de um Ransomware em python, feito para criptografar os arquivos de uma determinada pasta. O segundo é um Keylogger, também feito em python, com capacidade de gravar as teclas pressionadas e enviar um log para o envio, de forma automática.
Por fim, teremos uma reflexão sobre como podemos nos proteger desses e de outros ataques, e evitar sermos vítimas.

-------------------------------------------------------> Ramsoware <-------------------------------------------------------

Antes de iniciar sobre esse projeto, deixo um adendo, o código mostrado no vídeo não estava executando normalmente, então para não perder tempo tentando solucionar ele, acabei fazer outro com o mesmo objetivo.

<img width="707" height="292" alt="Erro-código" src="https://github.com/user-attachments/assets/48598604-9ead-4242-bd1d-72eca5781915" />

#Mensagem de erro dado ao executar o código do vídeo

  Utilizando a biblioteca cryptography.fernet, pudemos realizar a criptografia e posteriormente a descriptografia dos arquivos.
  No projeto, é apontado uma pasta alvo (para que o teste seja controlado), e em seguida é criado uma chave de criptografia e os arquivos dessa pasta é criptografado através do arquivo ransomware.py.
Com isso, o conteúdo presente no arquivo são substituído pelo conteúdo encriptado.
  Em seguida temos o arquivo descrip_rsw.py, que é responsávl por is na mesma pasta onde foi encriptado os arquivos, e fazer o processo reverso.
  Para que todo esse processo seja feito, é necessário que a chave criada ao executar o ransomware.py esteja intacta. Por isso que antes de chamar a função que realiza a encriptação, é feito uma verificação para que não afete os arquivos principais, que seriam a minha_chave.key, ransomware.py e descrip_rsw.py.

-------------------------------------------------------> Keylogger <-------------------------------------------------------

  Já no Keylogger pudemos ver como um código simples, com pouco mais de 50 linhas pode causar um dano tão grande.
  Utilizando a biblioteca pynput pudemos capturar todas as teclas pressionada após a execução do programa. Entretanto, para que tivessemos um log mais limpo, foi excluido algumas teclas na lista de captura pois sua ativação não seria relevante para o objetivo.
  Após verificar que a coleta de dados estava correta, e os dados estavam sendo armazenado em um arquivo txt, partimos para o próximo passo, exportar esses dados via e-mail.
  Utilizando a smtplib, conseguimos configurar um envio automático de emails com esse log, dessa forma, o atacante não precisa estar fisicamente conectado ao alvo para coletar as informações.

  
-------------------------------------------------------> Detecção e Proteção <-------------------------------------------------------

  
  A cada dia que passa os cyber ataques estão cada vez mais sofisticados, porém, na maoria dos casos isso ocorre por falha humana. Clicar em links suspeitos, utilizar senhas fracas, deixar senhas anotadas próximo ao computador, são atitudes que facilita a invasão do sistema. Por isso, o primeiro passo para a proteção é a conscientiação do usuário, para que ele tenha o dissernimento se algo pode prejudicar a segurança dele e da empresa, ou não.
  Uma forma de identificar um possível ataque, é quando você percebe que algum programa ou serviço está com um comportamento estranho. Janelas abrindo sozinho, lentidão em excesso, podem ser sinais de arquivos maliciosas, por isso, é sempre importante ter um bom antivirus para que ele faça essa verificação e essa proteção por você. Um exemplo interessante foi o que aconteceu comigo durante essa ultima aula. Enquanto digitava o código do Keylogger, assim que eu digitei o with "keyboard.Listener(on_press=on_press) as listener:", meu antivirua automaticamente identificou o arquivo como um keylogger e o excluiu. Isso mostra como um bom antivirus é essencial para garantir a segurança do ambiente, pois se fosse um keylogger externo, ele teria me protegido.
  <img width="788" height="221" alt="Captura de tela 2025-10-29 152839" src="https://github.com/user-attachments/assets/834a4ebc-885f-46a7-a986-f3ac2a8c1fce" />
