from __future__ import annotations

import logging
import shutil
import sys
from datetime import datetime
from pathlib import Path

# Diretório raiz do projeto: um nível acima desta pasta (scripts/).
PROJECT_DIR = Path(__file__).resolve().parent.parent
SOURCE_DIR = PROJECT_DIR / "to_backup"
BACKUP_DIR = PROJECT_DIR / "backups"
LOG_DIR = PROJECT_DIR / "logs"
LOG_FILE = LOG_DIR / "backup.log"

# Quantidade máxima de arquivos .zip mantidos.
MAX_BACKUPS = 7


def configure_logging() -> None:
    """Configura logs no arquivo e também no terminal."""
    LOG_DIR.mkdir(parents=True, exist_ok=True)

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(message)s",
        handlers=[
            logging.FileHandler(LOG_FILE, encoding="utf-8"),
            logging.StreamHandler(sys.stdout),
        ],
        force=True,
    )


def data_modification_time(arquivo: Path) -> float:
    # Retorna o timestamp da última modificação do arquivo(mover/renomeiar/delete/editar).
    return arquivo.stat().st_mtime


def remove_old_backups() -> None:
    """Mantém somente os MAX_BACKUPS arquivos de backup mais recentes."""
    backups = sorted(
        BACKUP_DIR.glob("backup_*.zip"),
        key=data_modification_time,
        reverse=True,
    )

    for old_backup in backups[MAX_BACKUPS:]:
        try:
            old_backup.unlink()
            logging.info("Backup antigo removido: %s", old_backup.name)
        except OSError:
            logging.exception(
                "Não foi possível remover o backup antigo: %s", old_backup
            )


def create_backup() -> Path:
    """Cria um ZIP da pasta de origem e retorna o caminho do arquivo."""
    if not SOURCE_DIR.exists():
        raise FileNotFoundError(f"A pasta de origem não existe: {SOURCE_DIR}")

    if not SOURCE_DIR.is_dir():
        raise NotADirectoryError(f"A origem não é uma pasta: {SOURCE_DIR}")

    # Não gera um ZIP vazio silenciosamente.
    if not any(SOURCE_DIR.iterdir()):
        raise ValueError(f"A pasta de origem está vazia: {SOURCE_DIR}")

    BACKUP_DIR.mkdir(parents=True, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    archive_base = BACKUP_DIR / f"backup_{timestamp}"

    created_archive = Path(
        shutil.make_archive(
            base_name=str(archive_base),
            format="zip",
            root_dir=str(SOURCE_DIR),
        )
    )

    return created_archive


def main() -> int:
    configure_logging()
    logging.info("Iniciando rotina de backup.")

    try:
        backup_path = create_backup()
        logging.info("Backup criado com sucesso: %s", backup_path.name)

        # A retenção só é executada depois de um backup novo ser criado.
        remove_old_backups()
        logging.info("Rotina de backup finalizada.")
        return 0

    except (OSError, ValueError, shutil.Error) as error:
        logging.exception("Falha durante a rotina de backup: %s", error)
        return 1

    except Exception:
        # Captura falhas inesperadas sem esconder o traceback do log.
        logging.exception("Erro inesperado durante a rotina de backup.")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
