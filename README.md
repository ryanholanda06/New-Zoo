# New Zoo — Sistema de gerenciamento de zoológico

Projeto acadêmico da disciplina de Banco de Dados I. O sistema permite gerenciar visitas, ingressos, atrações, animais, recintos, dietas, funcionários e atendimentos veterinários. A aplicação possui quatro perfis de acesso: visitante, funcionário, biólogo e veterinário.

## 1. Tecnologias utilizadas

- **Banco de dados:** PostgreSQL e SQL.
- **Backend:** Python, Flask, Flask-CORS e psycopg2.
- **Frontend:** HTML, CSS e JavaScript.
- **Prototipação:** Figma.

O frontend se comunica com o backend por requisições HTTP e respostas JSON. O backend é responsável pela autenticação, pelas permissões, pelas regras de negócio e pela execução das consultas no PostgreSQL. Não é necessário instalar Node.js ou npm para executar a aplicação.

## 2. Pré-requisitos

Instale os seguintes programas antes de iniciar:

- [Git](https://git-scm.com/), para obter o projeto.
- [Python 3](https://www.python.org/downloads/) (recomenda-se Python 3.12), com `pip` e `venv`.
- [PostgreSQL](https://www.postgresql.org/download/), com o servidor em execução.
- [pgAdmin 4](https://www.pgadmin.org/download/) (opcional, caso utilize o terminal `psql`).
- Um navegador web atualizado.

O VS Code pode ser utilizado para editar os arquivos e abrir os terminais, mas não é obrigatório.

## 3. Obter o projeto

Abra um terminal e execute:

```bash
git clone https://github.com/ryanholanda06/zoologico-backend.git
cd zoologico-backend
```

Caso já tenha clonado o repositório, utilize sua cópia local atualizada, sem sobrescrever alterações ainda não salvas.

## 4. Configurar o banco de dados

### Opção A — Utilizando o pgAdmin 4

1. Abra o pgAdmin e conecte-se ao servidor PostgreSQL local.
2. Clique com o botão direito em **Databases > Create > Database**.
3. Informe `zoologico` como nome do banco e clique em **Save**.
4. Selecione o banco `zoologico` e abra **Query Tool**.
5. Abra o arquivo `Backend/zoologico_schema.sql` e execute o script completo (F5). Esse arquivo cria as 19 tabelas e seus relacionamentos.
6. Ainda no banco `zoologico`, abra o arquivo `Backend/população_zoologico.sql` e execute o script completo (F5). Esse arquivo insere os dados fictícios utilizados na demonstração.
7. Confirme que os scripts terminaram sem erros.

### Opção B — Utilizando o terminal (`psql`)

A partir da raiz do repositório, com o PostgreSQL em execução:

```bash
psql -h 127.0.0.1 -p 5432 -U postgres -d postgres -c "CREATE DATABASE zoologico;"
psql -h 127.0.0.1 -p 5432 -U postgres -d zoologico -v ON_ERROR_STOP=1 -f "Backend/zoologico_schema.sql"
psql -h 127.0.0.1 -p 5432 -U postgres -d zoologico -v ON_ERROR_STOP=1 -f "Backend/população_zoologico.sql"
```

Informe a senha do usuário do PostgreSQL quando solicitado. Caso `psql` não esteja disponível no terminal, utilize o pgAdmin ou adicione o diretório de executáveis do PostgreSQL ao PATH.

**Importante:** escolha apenas uma das opções. Os scripts de criação e população devem ser executados uma única vez em um banco vazio. Se o banco já estiver corretamente configurado e populado, não execute novamente os scripts. O arquivo `consultas_zoologico.sql` contém consultas parametrizadas que são carregadas pelo backend e não deve ser executado integralmente no pgAdmin.

Para conferir a instalação, execute no banco `zoologico`:

```sql
SELECT COUNT(*) FROM pessoa;
SELECT COUNT(*) FROM animal;
SELECT COUNT(*) FROM ingresso;
```

Na população original do repositório, esses resultados são, respectivamente, 180, 150 e 268 registros. As quantidades podem mudar conforme a utilização do sistema.

## 5. Configurar a conexão com o PostgreSQL

Abra `Backend/conector.py` e confira os atributos da classe `Database`:

```python
self.host = "127.0.0.1"
self.port = "5432"
self.database = "zoologico"
self.user = "postgres"
self.password = "SUA_SENHA_DO_POSTGRESQL"
```

Substitua `SUA_SENHA_DO_POSTGRESQL` pela senha do usuário do PostgreSQL instalado em seu computador. Caso utilize outro usuário ou porta, ajuste os respectivos campos.

A senha do PostgreSQL é diferente das senhas das contas de demonstração do zoológico. Não publique credenciais reais no GitHub.

## 6. Instalar as dependências e executar o backend

Abra o **primeiro terminal** na raiz do projeto.

### Linux / macOS

```bash
cd Backend
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python app.py
```

### Windows (PowerShell)

```powershell
cd Backend
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe app.py
```

Os comandos do Windows utilizam diretamente o Python do ambiente virtual e não exigem ativação pelo PowerShell.

Se o ambiente virtual já estiver configurado, não é necessário recriá-lo. Em distribuições Debian/Ubuntu, caso a criação do ambiente virtual falhe por falta do módulo `venv`, instale o pacote `python3-venv` correspondente à versão do Python.

O Flask deverá iniciar em:

```text
http://127.0.0.1:5000
```

Mantenha esse terminal aberto. O endereço do backend é destinado às requisições da API, não à interface principal do site.

## 7. Executar o frontend

Abra um **segundo terminal**, a partir da raiz do projeto, sem encerrar o Flask.

### Linux / macOS

```bash
cd Frontend
python3 -m http.server 8000 --bind 127.0.0.1
```

### Windows

```powershell
cd Frontend
py -3 -m http.server 8000 --bind 127.0.0.1
```

Abra no navegador:

**[http://127.0.0.1:8000/](http://127.0.0.1:8000/)**

Utilize `127.0.0.1` nos dois serviços. O backend permite requisições do frontend nas origens `http://127.0.0.1:8000` e `http://127.0.0.1:5500` (alternativa com Live Server). Não abra o HTML diretamente pelo sistema de arquivos (`file://`) nem misture `localhost` com `127.0.0.1`, pois a autenticação utiliza cookies de sessão e CORS.

As imagens utilizadas na interface estão em `Frontend/assets/`. Quando presentes após a clonagem, não é necessário baixá-las novamente.

## 8. Contas de demonstração

Clique em **Entrar** na página inicial e utilize um dos seguintes usuários fictícios, incluídos na população do banco:

| Perfil | CPF | Senha |
| --- | --- | --- |
| Visitante | `90000000001` | `visitante123` |
| Funcionário | `90000000171` | `func123` |
| Biólogo | `90000000101` | `biologo123` |
| Veterinário | `90000000136` | `vet123` |

Digite o CPF com 11 dígitos. O sistema identifica o perfil automaticamente após o login. Utilize a opção de sair antes de testar outro perfil. As credenciais são exclusivamente para demonstração acadêmica.

## 9. Funcionalidades por perfil

| Perfil | Funcionalidades |
| --- | --- |
| Visitante | Consulta de atividades e vagas; compra de ingressos e pacotes; consulta de ingressos pessoais; avaliações e ranking de atrações. |
| Funcionário | Registro de alimentação, limpeza e manutenção; consulta de capacidade; registro de entradas; relatórios de vendas e fluxo de visitantes; consultas de animais, recintos, dietas e faturamento. |
| Biólogo | Rotinas de animais e recintos; consulta, cadastro e alteração de dietas por espécie; consulta de capacidade, cronograma, animais, recintos e avaliações. |
| Veterinário | Agendamento e conclusão de atendimentos; doenças e tratamentos; gestão de dietas; carga de trabalho; alocação e supervisão de recintos; rotinas e relatórios administrativos. |

A compra de ingressos permite selecionar atividades de uma mesma data sem conflitos de horário. A inteira custa R$ 40,00 e a meia R$ 20,00 por ingresso/pacote, independentemente da quantidade de atividades selecionadas. As avaliações são permitidas após a participação na atividade, conforme as regras do backend.

## 10. Verificação do funcionamento

Com os dois servidores em execução:

1. Entre como visitante, consulte o cronograma, selecione uma atividade futura com vagas e compre um ingresso. Confira em **Meus ingressos**.
2. Entre como funcionário e consulte a capacidade das atrações e os relatórios. Confira os registros de rotina dos animais e recintos.
3. Entre como biólogo e consulte as dietas, incluindo os filtros por espécie e recinto.
4. Entre como veterinário e consulte os atendimentos, os relatórios de doenças, a carga de trabalho e as alocações.

Realize testes que alterem registros em uma base de demonstração, e não em uma base que precise permanecer intacta.

Também é possível testar diretamente a API em um terminal (Linux/macOS, ou Git Bash no Windows):

```bash
curl -i -c cookies.txt -X POST http://127.0.0.1:5000/login \
  -H "Content-Type: application/json" \
  -d '{"cpf":"90000000001","senha":"visitante123"}'

curl -i -b cookies.txt http://127.0.0.1:5000/cronograma
curl -i -b cookies.txt http://127.0.0.1:5000/meus-ingressos
curl -i -b cookies.txt -X POST http://127.0.0.1:5000/logout
```

As requisições devem retornar HTTP 200 quando executadas com sucesso. O arquivo `cookies.txt` é temporário e não deve ser publicado. O frontend também possui um teste opcional com API simulada em `Frontend/tests/test_frontend.py`; consulte as instruções de testes em `Frontend/README.md`. Esse teste não substitui a validação com PostgreSQL real.

## 11. Estrutura do repositório

```text
zoologico-backend/
├── Backend/
│   ├── app.py
│   ├── conector.py
│   ├── consultas.py
│   ├── consultas_zoologico.sql
│   ├── usuarios.py
│   ├── permissoes.py
│   ├── ingressos.py
│   ├── avaliacoes.py
│   ├── requirements.txt
│   ├── zoologico_schema.sql
│   └── população_zoologico.sql
├── Frontend/
│   ├── index.html
│   ├── style.css
│   ├── app.js
│   ├── assets/
│   └── tests/
└── README.md
```

## 12. Solução de problemas

| Problema | Como verificar ou resolver |
| --- | --- |
| `ModuleNotFoundError` ao iniciar o Flask | Instale as dependências de `requirements.txt` no ambiente virtual utilizado para executar o backend. |
| `connection refused` do PostgreSQL | Verifique se o serviço PostgreSQL está em execução e se host e porta estão corretos. |
| `password authentication failed` | Confira usuário e senha em `Backend/conector.py`. |
| `database "zoologico" does not exist` | Crie o banco e execute os scripts conforme a seção 4. |
| `relation ... does not exist` | Confira se o esquema foi criado no banco configurado em `conector.py`. |
| Site não conecta à API ou apresenta erro de CORS | Mantenha o Flask em execução na porta 5000 e acesse o frontend pelo endereço `127.0.0.1:8000` ou `127.0.0.1:5500`. |
| Login inválido | Confira o CPF e a senha da tabela de demonstração, e se o banco foi populado. |
| Cronograma vazio | Limpe os filtros e confira se há atividades futuras com status `Agendada`. A população cria atividades para os três dias seguintes à execução; se o banco foi populado há mais tempo, essas atividades podem ter passado. Para demonstrar novamente a compra, utilize uma base nova e vazia com o esquema e a população atualizados, ou cadastre atividades futuras de forma controlada. Não repopule uma base existente. |
| Porta em uso | Encerre o processo que ocupa a porta necessária ou ajuste a configuração dos dois serviços de forma consistente. |
| Imagens não aparecem | Confira os arquivos em `Frontend/assets/` e atualize a página. Consulte `Frontend/assets/README.md` se precisar exportar novamente as imagens do Figma. |

Para encerrar a aplicação, pressione `Ctrl+C` nos dois terminais. O PostgreSQL mantém os dados persistidos.

## 13. Protótipo e observações

[Protótipo New-Zoo no Figma](https://www.figma.com/design/iu20YAEcczFBoFe9JzI1KO/New-Zoo)

O sistema é destinado à execução local e à demonstração acadêmica. As senhas de exemplo, a configuração de conexão e o modo de depuração do Flask não são adequados para implantação em produção. O login usa CPF, e não e-mail. Os registros de rotina representam a última operação, e a quantidade de entradas não equivale à ocupação instantânea do zoológico.
