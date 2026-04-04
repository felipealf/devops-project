# Relatorio Final - Fase 1

## 1. Objetivo da Fase

A Fase 1 teve como foco construir a base do projeto DevOps:
- aplicacao web com CRUD de tarefas
- testes automatizados
- pipeline de Integracao Continua (CI)
- infraestrutura como codigo com Terraform

## 2. Escopo Implementado

### 2.1 Aplicacao

Foi desenvolvida uma API web em Python/Flask com os endpoints:
- `POST /tasks` para criar tarefa
- `GET /tasks` para listar tarefas
- `GET /tasks/{id}` para consultar tarefa
- `PUT/PATCH /tasks/{id}` para atualizar tarefa
- `DELETE /tasks/{id}` para remover tarefa
- `GET /health` para verificacao de saude

### 2.2 Testes Automatizados

Foram criados testes com `pytest` para validar:
- healthcheck
- criacao e listagem de tarefas
- atualizacao de tarefa
- remocao de tarefa
- validacao de erro para payload invalido

### 2.3 Integracao Continua (CI)

Pipeline em `.github/workflows/ci.yml` com gatilhos em:
- push para `main`
- pull request para `main`

Etapas executadas:
1. checkout do codigo
2. setup do Python
3. instalacao de dependencias
4. execucao dos testes
5. validacao de build Python
6. validacao Terraform (`fmt` e `validate`)

### 2.4 Infraestrutura como Codigo (Terraform)

Foi estruturado o provisionamento com:
- VPC
- subnet publica
- internet gateway
- route table e associacao
- security group
- EC2 para aplicacao

Arquivos principais:
- `terraform/main.tf`
- `terraform/variables.tf`
- `terraform/outputs.tf`

## 3. Ferramentas Utilizadas

- GitHub (repositorio)
- GitHub Actions (CI)
- Python + Flask (aplicacao)
- Pytest (testes)
- Terraform (IaC)
- AWS (alvo de provisionamento)

## 4. Evidencias da Fase 1

Indicadores de conclusao:
- aplicacao executando localmente
- suite de testes validando comportamento esperado
- workflow de CI automatizando validacoes
- configuracao de infraestrutura declarativa em Terraform

## 5. Resultados Obtidos

- maior padronizacao do ciclo de desenvolvimento
- feedback rapido por testes automatizados
- reducao de risco de erro manual com pipeline
- base pronta para evolucao da Fase 2 (CD, containers e seguranca)

## 6. Dificuldades Encontradas e Solucoes

1. Ambiente local sem dependencias:
   - solucao: padronizacao via `requirements.txt` e ambiente virtual.
2. Validacao Terraform sem credenciais cloud:
   - solucao: uso de `terraform init -backend=false` e `terraform validate` no CI.
3. Problemas de import nos testes:
   - solucao: configuracao de `tests/conftest.py` para incluir raiz do projeto no path.

## 7. Melhorias Futuras (transicao para Fase 2)

1. publicar artefatos de deploy (imagem de container)
2. adicionar etapa de entrega continua (CD)
3. reforcar seguranca no pipeline
4. incluir monitoramento/logging mais robustos

## 8. Conclusao

A Fase 1 entregou uma base tecnica consistente de DevOps, cobrindo desenvolvimento, testes, CI e IaC. Essa fundacao permitiu evoluir para a Fase 2 com foco em entrega continua, containers, observabilidade e seguranca.
