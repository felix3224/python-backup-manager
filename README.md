# Script de Backup

Script Python que compacta o conteúdo da pasta `to_backups` em um arquivo ZIP e salva o backup na pasta `backups`.

O nome do arquivo inclui a data e a hora em que foi criado, por exemplo: `backup_teste_20261216_1642.zip`. A pasta `backups` é criada automaticamente, se necessário. A pasta `to_backups` precisa existir.

## Como usar

1. Coloque os arquivos que deseja copiar em `to_backups`.
2. No terminal, na pasta principal do projeto, execute:

   ```powershell
   cd scripts-backup-log
   python scripts\backup_script.py
   ```

O script informa se o backup foi criado ou se ocorreu um erro. Não são necessárias dependências externas; o script usa apenas a biblioteca padrão do Python.