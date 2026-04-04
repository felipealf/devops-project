# Relatorio Final - Fase 2

## 1. Objetivo da Fase

Esta fase ampliou o projeto para cobrir:
- Entrega Continua (CD)
- Containerizacao e orquestracao local
- Monitoramento e logging basicos
- Seguranca no pipeline
- Testes e qualidade automatizada
- Gerenciamento de configuracoes via variaveis de ambiente

## 2. Entrega Continua (CD)

### 2.1 Estrategia

Foi criado o workflow `.github/workflows/cd.yml` para executar apos sucesso da pipeline de CI na branch `main`.

### 2.2 Etapas do CD

1. Checkout do commit validado em CI.
2. Build da imagem Docker da aplicacao.
3. Scan de seguranca com Trivy (bloqueia vulnerabilidades HIGH/CRITICAL).
4. Push da imagem para GitHub Container Registry (GHCR) com tags:
   - `latest`
   - `sha-<commit>`

### 2.3 Beneficios

- Rastreabilidade por tag de commit.
- Publicacao automatica de artefato executavel.
- Gate de seguranca antes da distribuicao.

## 3. Containers e Orquestracao

### 3.1 Containerizacao

Arquivos implementados:
- `Dockerfile`
- `.dockerignore`

A aplicacao roda com `gunicorn`, em porta `5000`, com variaveis configuraveis.

### 3.2 Orquestracao local

Arquivo:
- `docker-compose.yml`

Recursos:
- Build da imagem
- Publicacao de porta `5000:5000`
- Healthcheck em `/health`
- Variaveis `APP_PORT` e `LOG_LEVEL`

### 3.3 Scripts de deploy

Arquivos:
- `scripts/deploy-local.ps1`
- `scripts/deploy-local.sh`

Fluxo:
1. Build da imagem
2. Remocao segura de container anterior
3. Subida de nova versao

## 4. Monitoramento, Logging e Observabilidade

Implementado no app:
- Logging de requisicoes HTTP com:
  - metodo
  - path
  - status code
  - tempo de resposta (ms)
- Endpoint de saude: `GET /health`

Valor pratico:
- Facilita diagnostico rapido
- Serve para probes de orquestrador e uptime check

## 5. Seguranca em DevOps

Praticas aplicadas:
- Scan de vulnerabilidades da imagem no CD (Trivy)
- `.dockerignore` para reduzir superficie da imagem
- Nao incluir segredos no repositorio
- Parametrizacao por ambiente (`.env.example`)

Melhorias recomendadas:
- Assinatura de imagem (cosign)
- SBOM automatica
- Scan de secrets (gitleaks)
- Dependabot para atualizacao de dependencias

## 6. Testes e Qualidade

Pipeline CI ja existente cobre:
- testes com `pytest`
- validacao de build Python
- `terraform fmt` e `terraform validate`

Combinado com CD:
- so publica imagem quando qualidade + testes passam.

## 7. Gerenciamento de Configuracoes

Foi adotado modelo baseado em variaveis de ambiente:
- `APP_PORT`
- `LOG_LEVEL`

Arquivo de referencia:
- `.env.example`

Beneficio:
- separa configuracao de codigo
- simplifica promocao entre ambientes

## 8. Demonstracao Pratica (roteiro)

1. Executar testes locais:
   - `python -m pytest -q`
2. Subir app em container:
   - `docker compose up --build -d`
3. Validar healthcheck:
   - `curl http://127.0.0.1:5000/health`
4. Fazer push para `main`.
5. Mostrar no GitHub:
   - CI concluida
   - CD gerando e publicando imagem no GHCR

## 9. Analise de Resultados

Resultados observados:
- Menor tempo para disponibilizar nova versao.
- Melhor previsibilidade de entrega (pipeline padronizada).
- Maior confianca por testes e gates de seguranca.

Limites atuais:
- Orquestracao ainda local (compose), sem cluster.
- Sem monitoramento avancado (Prometheus/Grafana).

## 10. Melhorias Futuras

1. Deploy automatizado em ambiente cloud apos push em `main`.
2. Observabilidade completa com Prometheus + Grafana + Loki.
3. Rollback automatizado em caso de healthcheck negativo.
4. Estrategia blue/green ou canary.
5. Politicas de seguranca com SAST/DAST no pipeline.
