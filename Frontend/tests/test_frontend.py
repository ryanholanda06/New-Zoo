"""Teste de interface com API simulada. Não acessa nem altera o PostgreSQL."""
from pathlib import Path
import json, os
from playwright.sync_api import sync_playwright
ROOT = Path(__file__).resolve().parents[1]
roles={'visitante':['cronograma','ingressos','avaliacoes'],'funcionario':['rotinas','capacidade','fluxo','vendas','animais','visitantes','financeiro','ranking','dietas','cronograma'],'biologo':['rotinas','dietas','animais','capacidade','cronograma','ranking'],'veterinario':['atendimentos','doencas','dietas','carga','alocacoes','rotinas','animais','visitantes','financeiro','equipe','capacidade','fluxo','vendas','ranking','cronograma']}
common={'id_animal':12,'nome_popular':'Anta','nome_cientifico':'Tapirus terrestris','nome_recinto':'Recinto 12','status_saude':'Saudável','data_ultima_alimentacao':'2026-10-15 08:00:00','id_especie':1,'id_recinto':12,'nome':'Pessoa Teste','cpf':'90000000136','cargo':'Veterinário','carga_horaria':40,'quantidade_recintos':2,'quantidade_animais':3,'id_atracao':1,'nome_atracao':'Observação de Anta','nota_media':'4.5','quantidade_avaliacoes':4,'descricao':'Exemplo','tipo':'Inteira','quantidade':'4','quantidade_ingressos':4,'quantidade_total':4,'faturamento':'160.00','faturamento_total':'160.00','valor_gasto':'160','email':'teste@example.invalid','capacidade_maxima':30,'capacidade_restante':27,'percentual_ocupacao':'60','quantidade_visitantes':3,'quantidade_entradas':4,'quantidade_atendimentos':5,'especializacao':'Veterinario','ano':2026,'mes':10,'data':'2026-10-15','dia_semana':4,'data_visita':'2026-10-15','data_compra':'2026-10-01','horario_inicio':'08:00:00','horario_fim':'09:00:00','data_hora_entrada':'2026-10-15 08:15:00','status':'Realizado','status_compra':'Pago','preco':'40.00','id_ingresso':251,'id_atividade':101,'ingressos_vendidos':3,'entradas_registradas':2,'vagas_restantes':27,'vagas_disponiveis':27,'data_ultima_limpeza':'2026-10-15','data_ultima_manutencao':'2026-10-15','tipo_habitat':'Floresta','id_dieta':61,'tipo_alimento':'Frutas','frequencia':'Diária','porcao':'3 kg','horario':'09:00:00','id_atendimento':82,'data_agendada':'2026-10-15 08:00:00','data_realizada':None,'cpfs_veterinarios':['90000000136'],'veterinarios':['Pessoa Teste'],'doenca_diagnosticada':'Dermatite','tratamento':'Cuidados','doenca':'Dermatite','quantidade_diagnosticos':1,'tratamentos':['Cuidados'],'responsabilidade':'Alocação','nome_visitante':'Pessoa Teste','status_ingresso':'Utilizado','nota':5,'comentario':'Ótimo','data_hora':'2026-10-15 14:00:00'}
requests=[]; errors=[]; passed=[]
allowed={
 '/login':set(roles),'/logout':set(roles),'/usuario':set(roles),
 '/comprar-ingresso':{'visitante'},'/meus-ingressos':{'visitante'},'/avaliar-atracao':{'visitante'},
 '/registrar-alimentacao':{'funcionario','biologo','veterinario'},'/registrar-limpeza':{'funcionario','biologo','veterinario'},'/registrar-manutencao':{'funcionario','biologo','veterinario'},
 '/rotina-animais':{'funcionario','biologo','veterinario'},'/rotina-recintos':{'funcionario','biologo','veterinario'},'/animais-por-especie':{'funcionario','biologo','veterinario'},'/animais-recintos':{'funcionario','biologo','veterinario'},'/ocupacao-recintos':{'funcionario','biologo','veterinario'},'/recintos-ocupacao-50':{'funcionario','biologo','veterinario'},'/dietas':{'funcionario','biologo','veterinario'},'/especies':{'funcionario','biologo','veterinario'},'/capacidade-atracoes':{'funcionario','biologo','veterinario'},
 '/cadastrar-dieta':{'biologo','veterinario'},'/alterar-dieta':{'biologo','veterinario'}}
for p in ['/relatorio-fluxo','/fluxo-visitantes','/relatorio-vendas','/faturamento-total','/faturamento-por-tipo','/faturamento-mensal','/visitantes-mais-ingressos','/visitantes-gastos-acima-media','/visitantes-sem-avaliacao','/acessos','/registrar-entrada']:allowed[p]={'funcionario','veterinario'}
for p in ['/atendimentos','/agendar-atendimento','/concluir-atendimento','/relatorio-doencas','/carga-funcionarios','/alocacoes','/alocar-funcionario','/alocar-biologo','/remover-alocacao','/remover-supervisao','/atendimentos-por-veterinario','/veterinarios-acima-media','/funcionarios-especializados']:allowed[p]={'veterinario'}
for p in ['/cronograma','/atracoes','/ranking-atracoes','/atracoes-bem-avaliadas','/avaliacoes']:allowed[p]=set(roles)
assert len(allowed)==49,len(allowed)
def fill(form,page,values):
    for key,value in values.items():
        n=page.locator(f'#{form} [name="{key}"]')
        if n.evaluate('(e)=>e.tagName')=='SELECT':n.select_option(str(value))
        else:n.fill(str(value))
def expect_request(path,method,body=None):
    assert any(r[1]==path and r[2]==method and (body is None or r[3]==body) for r in page.evaluate('window.mockRequests')), (path,method,body)
def click_submit(page,form,button=None):
    page.locator(f'#{form} '+(button or 'button[type="submit"], #'+form+' button:not([type])')).first.click()
    page.wait_for_timeout(160)
with sync_playwright() as pw:
    chromium=os.environ.get('CHROMIUM_PATH','/usr/bin/chromium')
    browser=pw.chromium.launch(**({} if chromium=='playwright' else {'executable_path':chromium}),args=['--no-sandbox'])
    for role,pages in roles.items():
        state={'logged':False,'error':False}
        ctx=browser.new_context(viewport={'width':1440,'height':1000});page=ctx.new_page();page.on('pageerror',lambda err:errors.append(str(err)))
        page.goto('about:blank');page.set_content((ROOT/'index.html').read_text().replace('<script defer src="app.js"></script>','').replace('<link rel="stylesheet" href="style.css">',''))
        page.add_style_tag(content=(ROOT/'style.css').read_text())
        page.evaluate("""({role,allowed,common})=>{window.mockRequests=[];window.mockLogged=false;window.mockError=false;window.mockEmpty=false;window.fetch=async(url,opts={})=>{const path=new URL(url).pathname,method=opts.method||'GET',body=opts.body?JSON.parse(opts.body):null;window.mockRequests.push([role,path,method,body]);const response=(data,status=200)=>new Response(JSON.stringify(data),{status,headers:{'Content-Type':'application/json'}});if(path==='/login'){window.mockLogged=true;return response({usuario:{nome:'Pessoa Teste',cpf:common.cpf,perfil:role}})}if(path==='/logout'){window.mockLogged=false;return response({mensagem:'Logout'})}if(!window.mockLogged)return response({erro:'Não autenticado'},401);if(!allowed[path]?.includes(role))return response({erro:'Sem permissão'},403);if(path==='/usuario')return response({nome:'Pessoa Teste',cpf:common.cpf,perfil:role});if(window.mockError&&path==='/comprar-ingresso')return response({erro:'Sem vagas'},400);if(method!=='GET')return response({mensagem:'Operação realizada',registro:common},method==='POST'?201:200);if(window.mockEmpty)return response([]);let row={...common};if(path==='/cronograma')Object.assign(row,{data:'2099-01-01',status:'Agendada'});if(path==='/atendimentos')Object.assign(row,{status:'Agendado',tipo:'Consulta de rotina'});return response([row])}}""",{'role':role,'allowed':{k:list(v) for k,v in allowed.items()},'common':common})
        page.evaluate('location.hash="login"');page.add_script_tag(content=(ROOT/'app.js').read_text());page.locator('#login-form').wait_for();fill('login-form',page,{'cpf':common['cpf'],'senha':'teste'});page.locator('#login-form button').click();page.locator('.sidebar').wait_for()
        assert page.locator('.sidebar a').count()==len(pages)
        for key in pages:
            page.locator(f'.sidebar a[href="#{key}"]').click();page.wait_for_timeout(130)
            page.locator('#content .loading').wait_for(state='hidden',timeout=5000)
            assert page.locator('#content .error').count()==0,(role,key,page.locator('#content').inner_text()[:200])
            passed.append((role,key))
        if role=='visitante':
            page.locator('.sidebar a[href="#cronograma"]').click();page.locator('[data-activity]').wait_for();page.locator('[data-activity]').first.click();page.locator('#purchase').click();page.locator('#dialog-ok').click();page.locator('.ticket').wait_for();expect_request('/comprar-ingresso','POST',{'tipo':'Inteira','atividades':[101]})
            page.locator('.sidebar a[href="#cronograma"]').click();page.locator('[data-activity]').wait_for();page.evaluate('window.mockError=true');page.locator('[data-activity]').first.click();page.locator('#purchase').click();page.locator('#dialog-ok').click();page.wait_for_timeout(150);assert 'Sem vagas' in page.locator('#toast').inner_text();assert page.url.endswith('#cronograma');page.evaluate('window.mockError=false')
            page.evaluate('window.mockEmpty=true');page.locator('#schedule-filter button').click();page.locator('.activity').wait_for(state='hidden');assert 'Nenhuma atividade futura' in page.locator('#activities').inner_text();page.evaluate('window.mockEmpty=false')
            page.evaluate('location.hash="atendimentos"');page.wait_for_timeout(200);assert page.url.endswith('#cronograma')
            page.locator('.sidebar a[href="#avaliacoes"]').click();page.locator('#review-form').wait_for();fill('review-form',page,{'id_atracao':1,'nota':5,'comentario':'Teste'});click_submit(page,'review-form');expect_request('/avaliar-atracao','POST',{'id_atracao':1,'nota':5,'comentario':'Teste'})
        if role=='funcionario':
            page.locator('.sidebar a[href="#rotinas"]').click();page.locator('#feed-form').wait_for();fill('feed-form',page,{'id_animal':12});click_submit(page,'feed-form');expect_request('/registrar-alimentacao','POST',{'id_animal':12});page.locator('#recinto-form').wait_for();fill('recinto-form',page,{'id_recinto':12});click_submit(page,'recinto-form','button[value="limpeza"]');expect_request('/registrar-limpeza','POST',{'id_recinto':12});page.locator('#recinto-form').wait_for();fill('recinto-form',page,{'id_recinto':12});click_submit(page,'recinto-form','button[value="manutencao"]');expect_request('/registrar-manutencao','POST',{'id_recinto':12})
            page.locator('.sidebar a[href="#capacidade"]').click();page.locator('#entry-form').wait_for();fill('entry-form',page,{'id_ingresso':251,'id_atividade':101});click_submit(page,'entry-form');expect_request('/registrar-entrada','POST',{'id_ingresso':251,'id_atividade':101})
        if role in ['biologo','veterinario']:
            page.locator('.sidebar a[href="#dietas"]').click();page.locator('#diet-form').wait_for();fill('diet-form',page,{'id_especie':1,'descricao':'Teste','tipo_alimento':'Fruta','frequencia':'Diária','porcao':'3 kg','horario':'09:00'});click_submit(page,'diet-form');expect_request('/cadastrar-dieta','POST');page.locator('[data-edit-diet]').first.click();click_submit(page,'diet-form');expect_request('/alterar-dieta','PUT')
        if role=='veterinario':
            page.locator('.sidebar a[href="#atendimentos"]').click();page.locator('#appointment-form').wait_for();fill('appointment-form',page,{'id_animal':12,'tipo':'Consulta de rotina','data_agendada':'2099-01-01T09:00'});click_submit(page,'appointment-form');expect_request('/agendar-atendimento','POST');page.locator('#finish-form').wait_for();fill('finish-form',page,{'id_atendimento':82,'doenca_diagnosticada':'Dermatite','tratamento':'Teste'});click_submit(page,'finish-form');expect_request('/concluir-atendimento','POST');
            page.locator('.sidebar a[href="#alocacoes"]').click();page.locator('#allocate-form').wait_for()
            for responsibility,add,remove in [('Alocação','/alocar-funcionario','/remover-alocacao'),('Supervisão','/alocar-biologo','/remover-supervisao')]:
                fill('allocate-form',page,{'cpf':common['cpf'],'id_recinto':12,'responsabilidade':responsibility});click_submit(page,'allocate-form','button[value="add"]');expect_request(add,'POST');page.locator('#allocate-form').wait_for();fill('allocate-form',page,{'cpf':common['cpf'],'id_recinto':12,'responsabilidade':responsibility});page.locator('#allocate-form button[value="remove"]').click();page.locator('#dialog-ok').click();page.wait_for_timeout(150);expect_request(remove,'DELETE')
        page.locator('#logout').click();page.locator('#login-form').wait_for();requests.extend(page.evaluate('window.mockRequests'));ctx.close()
    browser.close()

assert not errors, errors
reached={r[1] for r in requests}; missing=set(allowed)-reached
print('Telas navegadas:',len(passed));print('Rotas alcançadas:',len(reached),'de',len(allowed));print('Rotas não alcançadas:',sorted(missing));print('Erros JS:',errors);assert not missing
assert not [(r,p) for r,p,m,b in requests if p in allowed and r not in allowed[p]]
print('Permissões e operações verificadas com API simulada.')
