import shutil
from datetime import datetime
from pathlib import Path

files = Path(__file__).parent.parent

SOURCE_DIR = files / "to_backups"
DESTINATION_DIR = files / "backups"

if not SOURCE_DIR.is_dir():
    print(f"Erro: pasta de origem não encontrada: {SOURCE_DIR}")
    raise SystemExit(1)

DESTINATION_DIR.mkdir(parents=True, exist_ok=True)

timestamp = datetime.now().strftime("%Y%m%d_%H%M")
backup_name = f"backup_teste_{timestamp}"

caminho_do_backup = DESTINATION_DIR / backup_name
print(caminho_do_backup)

try:
    shutil.make_archive(
        base_name=caminho_do_backup,
        format="zip",
        root_dir=SOURCE_DIR,
    )
    print(f"Backup criado com sucesso: {caminho_do_backup}")

except PermissionError:
    print("Erro: sem permissão para ler a origem ou gravar no destino.")
    raise SystemExit(1)
