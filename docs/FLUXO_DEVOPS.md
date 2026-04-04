# Fluxograma DevOps

```mermaid
flowchart TD
    A[Dev cria/ajusta codigo] --> B[Commit e push para main ou PR]
    B --> C[GitHub Actions - CI]
    C --> C1[Instala dependencias]
    C1 --> C2[Executa testes pytest]
    C2 --> C3[Valida build Python]
    C3 --> C4[Terraform fmt e validate]
    C4 --> D{CI OK?}
    D -- Nao --> E[Falha e feedback rapido]
    D -- Sim --> F[GitHub Actions - CD]
    F --> F1[Build imagem Docker]
    F1 --> F2[Scan de seguranca Trivy]
    F2 --> G{Imagem segura?}
    G -- Nao --> H[Pipeline bloqueia release]
    G -- Sim --> I[Push para GHCR latest + sha]
    I --> J[Deploy local via docker compose/scripts]
    J --> K[Healthcheck /health]
    K --> L[Aplicacao disponivel]
```

## Demonstracao pratica sugerida

1. Mostrar endpoint local funcionando.
2. Rodar `python -m pytest -q`.
3. Rodar `docker compose up --build -d`.
4. Testar `curl http://127.0.0.1:5000/health`.
5. Fazer push e abrir GitHub Actions:
   - CI verde
   - CD verde
6. Mostrar imagem publicada no GHCR.
