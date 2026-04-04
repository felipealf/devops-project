# Plataforma Web de Gerenciamento de Tarefas

Projeto focado em praticas de DevOps com:
- Aplicacao web Python (CRUD de tarefas).
- Testes automatizados com `pytest`.
- Pipeline de CI com GitHub Actions.
- Pipeline de CD com publicacao de imagem Docker no GHCR.
- Containerizacao com Docker e orquestracao local com Docker Compose.
- Infraestrutura como codigo com Terraform (AWS).

## 1. Documentacao de Planejamento

### 1.1 Descricao do Projeto

Aplicacao web simples para criar, listar, atualizar e remover tarefas.

Objetivo principal:
- Implementar praticas de DevOps no ciclo de desenvolvimento.

Objetivos especificos:
- Automatizar integracao continua.
- Provisionar infraestrutura em nuvem via IaC.
- Executar testes automatizados em cada alteracao.
- Padronizar fluxo de desenvolvimento e entrega.

### Requisitos Funcionais
- Criar tarefas.
- Listar tarefas.
- Atualizar tarefas.
- Remover tarefas.

### Requisitos Nao Funcionais
- Codigo versionado em GitHub.
- Pipeline CI automatizado.
- Infraestrutura provisionada via Terraform.
- Execucao automatica de testes.
- Deploy automatizado (opcional nesta fase).

## 2. Plano de Integracao Continua

Pipeline em `.github/workflows/ci.yml` executada em:
- `push` para `main`
- `pull_request` para `main`

Etapas:
1. Checkout do codigo.
2. Setup do Python e instalacao de dependencias.
3. Execucao de testes automatizados.
4. Validacao de build da aplicacao (`compileall`).

Ferramentas:
- GitHub: repositorio de codigo.
- GitHub Actions: CI.
- Python + Flask: aplicacao.
- Pytest: testes.
- Terraform: infraestrutura.

## 3. Especificacao da Infraestrutura (Terraform)

Arquivos em `terraform/` provisionam:
- VPC
- Subnet publica
- Internet Gateway
- Route Table e associacao
- Security Group (SSH e HTTP)
- EC2 para a aplicacao

## 4. Como executar localmente

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
pytest -q
python app/app.py
```

API local:
- `GET /health`
- `POST /tasks`
- `GET /tasks`
- `GET /tasks/{id}`
- `PUT /tasks/{id}`
- `DELETE /tasks/{id}`

Exemplo de criacao de tarefa:

```bash
curl -X POST http://127.0.0.1:5000/tasks ^
  -H "Content-Type: application/json" ^
  -d "{\"title\":\"Estudar Terraform\",\"description\":\"Criar VPC e EC2\"}"
```

## 5. Como aplicar Terraform

```bash
cd terraform
terraform init
terraform plan
terraform apply
```

Variaveis principais:
- `region`
- `project_name`
- `vpc_cidr`
- `public_subnet_cidr`
- `instance_type`
- `allowed_ingress_cidr`
- `key_name`

## 6. Fase 2 - CD, Containers, Monitoramento e Seguranca

### Entrega Continua (CD)
- Workflow: `.github/workflows/cd.yml`
- Gatilho: sucesso do workflow de CI na `main`
- Passos:
  1. Build da imagem Docker
  2. Scan de seguranca com Trivy
  3. Push para GHCR (`latest` e `sha-<commit>`)

### Containers e orquestracao
- `Dockerfile`
- `docker-compose.yml`
- Scripts de deploy:
  - `scripts/deploy-local.ps1`
  - `scripts/deploy-local.sh`

Subir localmente com containers:

```bash
docker compose up --build -d
curl http://127.0.0.1:5000/health
```

### Documentacao da fase 2
- Relatorio da fase 1: `docs/RELATORIO_FASE1.md`
- Relatorio detalhado: `docs/RELATORIO_FASE2.md`
- Fluxograma + demonstracao: `docs/FLUXO_DEVOPS.md`
