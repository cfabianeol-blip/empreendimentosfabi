# Configuração antes de publicar

O catálogo fica em `catalog.json`, criado pelo servidor quando o primeiro bolo ou contato for salvo. Ele guarda bolos, fotos, logo e contatos públicos. Contas de clientes ficam em `customers.json`, com as senhas protegidas por hash. Faça cópia de segurança dos arquivos necessários.

## Acesso de administrador

Não configure credenciais em computador compartilhado da escola. No computador que você controla, configure usuário e senha no ambiente antes de iniciar o servidor. No PowerShell:

```powershell
$env:ADMIN_USERNAME = "seu-usuario-admin"
$env:ADMIN_PASSWORD = "uma-senha-forte"
.\venv\Scripts\python.exe web_server.py
```

Essas variáveis valem só para aquela janela. Na hospedagem, configure `ADMIN_USERNAME`, `ADMIN_PASSWORD` e `GOOGLE_GEMINI_API_KEY` nas variáveis secretas do serviço. Não coloque credenciais no HTML ou no repositório.

## Contas de cliente

Clientes podem criar uma conta com usuário e senha de pelo menos 8 caracteres. As credenciais são gravadas em `customers.json` como hash com salt. O login do cliente e o login administrativo são separados.

## Atendimento e opiniões

Conversas do Gemini e opiniões ficam em `customer_service.sqlite3`, arquivo local ignorado pelo Git. O painel admin permite abrir conversas, ver contatos opcionais, mudar situação e deixar notas internas. Feedbacks ficam separados por cliente novo, atual ou antigo, com nota e acompanhamento. O formulário informa que a equipe lerá os registros; nome e WhatsApp são opcionais. Faça cópia protegida do banco se precisar guardar os registros e remova-o do computador quando não precisar mais deles.

## Frete estimado por rota

Na área admin, informe CEP ou endereço comercial de origem, taxa base, preço por quilômetro e limite opcional da área de entrega. A origem fica em `delivery_settings.json`, fora do catálogo público. Para preservar endereço residencial, prefira um CEP comercial de referência. A origem e o CEP do cliente são enviados ao Google quando a estimativa é solicitada. O CEP representa uma região aproximada; confirme o valor final no WhatsApp.

Para ativar rotas, o responsável pelo projeto precisa configurar `GOOGLE_MAPS_API_KEY` como variável secreta do servidor e habilitar a Routes API no projeto Google Cloud. A API exige faturamento habilitado e pode cobrar por solicitação; configure limites de cota antes de ativar. Sem a chave, o botão informa que o cálculo ainda não está ativado. Não publique a chave no código ou no HTML.

## Publicação

O servidor local usa `127.0.0.1`, acessível apenas neste computador. Para publicar, use hospedagem Python com HTTPS, configure `HOST=0.0.0.0` e a porta exigida pela hospedagem. A sessão expira em até oito horas e é encerrada ao reiniciar o servidor. Antes de uma loja com tráfego real, use armazenamento persistente e sessões compartilhadas se a hospedagem executar vários processos.
