# Python Backup Script — versão aprimorada

Script simples em Python para criar backups compactados (`.zip`) de uma pasta. Esta versão acrescenta tratamento de erros, logs e retenção automática dos backups antigos.

## Funcionalidades

- Compacta o conteúdo de `to_backup/` em um arquivo ZIP.
- Usa data e hora no nome do arquivo para evitar sobrescrever backups anteriores.
- Registra sucessos e falhas em `logs/backup.log` e no terminal.
- Mantém os **7 backups mais recentes** e remove os mais antigos.
- Retorna código de saída `0` quando termina com sucesso e `1` quando ocorre uma falha.

## Estrutura

```text
python-backup-script-improved/
├── backups/             # Arquivos ZIP guardados aqui
├── logs/                # Histórico da execução do script
├── scripts/
│   └── backup.py        # Script principal
├── to_backup/           # Coloque aqui os arquivos que deseja compactar e salvar
├── .gitignore
└── README.md
```

As pastas `backups/`, `logs/` e `to_backup/` são criadas quando necessário, mas o conteúdo local delas não deve ser enviado ao Git.

## Como executar

Abra o terminal na pasta raiz do projeto.

### Windows (PowerShell)

```powershell
python scripts/backup.py
```

### Linux / macOS

```bash
python3 scripts/backup.py
```

Coloque primeiro algum arquivo dentro de `to_backup/`. Se a pasta estiver vazia, o script registra uma falha e não cria um ZIP vazio.

## Teste rápido no Windows

```powershell
"Meu primeiro arquivo" | Set-Content to_backup\teste.txt
python scripts/backup.py
Get-ChildItem backups
Get-Content logs\backup.log
```

## Configurar a retenção

No início de `scripts/backup.py`, altere:

```python
MAX_BACKUPS = 7
```

Por exemplo, `MAX_BACKUPS = 10` mantém os dez arquivos ZIP mais recentes. A limpeza acontece somente depois que um novo backup é criado com sucesso.

## O que os logs registram?

Cada registro contém data/hora, nível (`INFO`, `ERROR` etc.) e mensagem. O log fica em `logs/backup.log`. Ele ajuda a responder perguntas como:

- Quando o backup foi iniciado?
- O arquivo foi criado?
- Houve erro ao acessar a pasta?
- Quais backups antigos foram removidos?

## Cuidados importantes

- Este projeto é didático. Um backup salvo no mesmo disco da origem não protege contra falha física desse disco.
- Não coloque senhas, chaves, documentos pessoais ou dados confidenciais em um repositório público.
- Para uso real, considere uma cópia em outro disco ou armazenamento remoto, controle de acesso e testes periódicos de restauração.
- A retenção considera somente arquivos com o padrão `backup_*.zip` dentro de `backups/`.

## Conceitos de Python praticados

`pathlib` para caminhos e diretórios; `logging` para registrar eventos; `try/except` para tratar erros; `shutil.make_archive()` para compactar; `datetime` para gerar nomes com data/hora; `Path.unlink()` para remover backups antigos.
