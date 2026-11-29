# New-Zoo — Frontend

Frontend em HTML, CSS e JavaScript puro para o projeto acadêmico de Banco de Dados. Baseado no protótipo New-Zoo e nas 49 rotas da versão de `Backend/app.py` consultada no GitHub (branch `main`). Não é preciso Node.js, npm, React ou Tailwind para executar a aplicação. Não altera o esquema ou os scripts SQL.

## Executar com o backend existente

1. Mantenha sua pasta `Backend` e seu banco PostgreSQL atuais. Faça backup de sua pasta `Frontend` antes de substituí-la pelos arquivos deste pacote. **Não execute a população novamente sobre um banco já populado.** Se for instalar do zero, crie o banco `zoologico` no pgAdmin, execute `zoologico_schema.sql` e depois `população_zoologico.sql`, conforme o backend existente. O arquivo `consultas_zoologico.sql` é carregado por Python e não deve ser executado inteiro como script de instalação no pgAdmin, pois contém parâmetros.
2. Confira host, porta, nome do banco, usuário e senha locais em `Backend/conector.py`. Não publique credenciais reais.
3. Terminal 1, a partir da raiz do repositório:

```bash
cd Backend
# Caso ainda não exista um ambiente virtual:
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

Se o ambiente virtual já estiver configurado, basta ativá-lo e iniciar `app.py`.

4. Terminal 2, a partir da raiz do repositório:

```bash
cd Frontend
python3 -m http.server 8000 --bind 127.0.0.1
```

Abra **http://127.0.0.1:8000/**. Use `127.0.0.1` nos dois serviços, não misture com `localhost`, porque o backend configura CORS e cookies para os endereços especificados. Também é possível servir em `http://127.0.0.1:5500` com Live Server, conforme o CORS existente.

### Imagens do Figma

Execute `bash baixar_imagens.sh` dentro de `Frontend` para tentar recuperar os arquivos originais. Os endereços de exportação são temporários, fornecidos pela integração do Figma em 29/11/2026; se expirarem ou exigirem autorização, siga `assets/README.md` para exportar manualmente. O ambiente de desenvolvimento do ChatGPT não conseguiu baixar esses arquivos (DNS bloqueado). Por isso as fotos/logotipo não acompanham este ZIP. A interface usa alternativas quando faltam as imagens, e não depende das URLs do Figma em tempo de execução. Poppins e Inter são utilizados quando disponíveis localmente; há fallback para fonte do sistema. A Home e o Login no Figma não foram alterados; as versões web são adaptações responsivas, não cópias pixel a pixel.

### Contas de demonstração

As contas abaixo são fictícias, conforme população e backend do projeto. Se sua população local for outra, confirme os CPFs no PostgreSQL.

| Perfil | CPF | Senha demo |
|---|---|---|
| Visitante | 90000000001 | visitante123 |
| Funcionário | 90000000171 | func123 |
| Biólogo | 90000000101 | biologo123 |
| Veterinário | 90000000136 | vet123 |

A autenticação usa CPF, não e-mail: o Flask recebe `cpf` e `senha`. A tela de Login implementada mantém o estilo geral do Figma, mas adapta o campo para CPF e não promete cadastro ou recuperação de senha, funcionalidades inexistentes no backend. As senhas acima são acadêmicas, não adequadas a produção. O frontend não armazena senhas nem tenta conectar ao PostgreSQL diretamente; usa cookies de sessão e `credentials: 'include'`.

## Estrutura

- `index.html`: documento principal e confirmação de operações.
- `style.css`: estilo responsivo inspirado no Figma (verde, creme, amarelo, cards, menus, tabelas).
- `app.js`: cliente HTTP, autenticação, navegação, formulários, componentes reutilizáveis, consultas e integração das 49 rotas.
- `baixar_imagens.sh`: recuperação opcional de ativos do Figma; `assets/README.md` descreve a exportação manual.
- `tests/test_frontend.py`: teste de interface com API simulada (sem alterar o banco).

## Funcionalidades

34 telas lógicas por perfil (17 tipos de tela reaproveitados): visitante (3), funcionário (10), biólogo (6), veterinário (15). Os menus são definidos conforme as permissões do Flask. O backend é a autoridade de autorização, capacidade, concorrência, datas, avaliações e integridade. O frontend não replica as consultas SQL nem inventa dados: os resultados vêm de requisições HTTP. Filtros suportados pela API são enviados como parâmetros de consulta; filtros de ingressos pessoais e busca/paginação de tabelas são locais.

- Visitante: cronograma, seleção de atividades da mesma data sem sobreposição, compra de ingresso/pacote (preço do backend: inteira R$ 40 e meia R$ 20), ingressos agrupados por ID, avaliações de atrações, ranking e notas.
- Funcionário: alimentação, limpeza e manutenção, capacidade e entradas, fluxo, vendas, animais e recintos, análise de visitantes, faturamento, ranking, dietas (consulta) e cronograma.
- Biólogo: rotinas, cadastro e alteração de dietas, espécies/recintos, capacidade (sem registrar entrada), cronograma, ranking.
- Veterinário: atendimentos, doenças/tratamentos, dietas, carga de trabalho, alocações e supervisões, rotinas, animais, visitantes, faturamento, equipe veterinária, capacidade/entradas, fluxo, vendas, ranking e cronograma.

**Regras respeitadas:** pacote com preço único, não somar preço por atividade; avaliação somente após participação; alterações de dieta não mudam espécie; relatório de fluxo distingue entradas de visitantes por grupo; registros de rotina representam somente última operação; o relatório financeiro por atração conta valor integral do pacote; não se afirma ocupação instantânea sem registro de saída.

## Testes

Foi executada verificação de sintaxe JavaScript (`node --check app.js`) e teste em navegador Chromium com API simulada: 34 telas navegadas, 49 rotas chamadas e zero erros JavaScript nesse cenário. A simulação NÃO valida SQL, transações reais, cookies/CORS reais nem concorrência no PostgreSQL. O teste simula a API dentro do navegador; não grava no banco. Para reproduzir (opcional, instalação de Playwright/Chromium necessária):

```bash
python3 -m pip install playwright
python3 tests/test_frontend.py
```

O teste usa `/usr/bin/chromium` por padrão no Linux. Se necessário, ajuste `CHROMIUM_PATH` (ou instale o navegador do Playwright e use `CHROMIUM_PATH=playwright`).

### Verificação final com PostgreSQL real

Com a aplicação iniciada, teste cada conta e seus menus. Para visitante, selecione uma atividade futura e confira os ingressos, inclusive preço por pacote. Para funcionário, filtre relatórios, registre rotinas e confira os dados. Para biólogo, cadastre/edite dieta e confirme que não há opção de registrar entrada. Para veterinário, consulte relatórios, agende atendimento, teste uma alocação e sua remoção. Faça operações que escrevem dados em banco de teste, não na base de entrega. Observe o terminal do Flask e a aba Network do navegador. O cronograma retorna apenas atividades futuras agendadas; se não houver nenhuma, atualize a população de demonstração de forma controlada ou use o banco de teste já populado com atividades futuras. Não crie dados de teste no banco de entrega sem combinar com a equipe.

## Git

Este pacote é uma entrega de arquivos locais. Nenhum commit foi enviado ao GitHub. A pasta `Frontend` anterior no repositório ainda continha páginas da gráfica; mantenha uma cópia de segurança. Adicione somente os arquivos desejados em uma branch nova, verifique o diff e abra um pull request. Não sobrescreva alterações recentes dos colegas nem execute `git add .` sem revisar.
