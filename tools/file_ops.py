from config import WORKSPACE_DIR
from parameters import SystemParameters
import os
import logging
from pathlib import Path

logger = logging.getLogger("tools.file_ops")


def write_to_file(filename:str, content:str):
    full_path = Path(WORKSPACE_DIR) / filename

    content_size_mb = len(content.encode('UTF-8'))/(1024*1024)

    max_size = SystemParameters.FileOps.MAX_FILE_SIZE_MB
    if(content_size_mb > max_size):
        logging.error(f"File Size too large: {content_size_mb}MB "
                      f"exceeds limit of {max_size}MB")
        return (
            f"Error: content is {content_size_mb:.2f}MB which "
            f"exceeds the {max_size}MB limit. File not written."
        )


    full_path.parent.mkdir(parents=True, exist_ok=True)

    full_path.write_text(
        content,
        encoding=SystemParameters.FileOps.ENCODING
    )

    full_path.write_text(content, encoding=SystemParameters.FileOps.ENCODING)

    logger.info(f"Wrote to file: {full_path} ({content_size_mb:.2f}MB)")
    return f"Successfully written to {path} ({content_size_mb:.2f}MB)"

def read_file(filename:str) -> str:
    path = Path(WORKSPACE_DIR) / filename
    
    if(not path.exists()):
        logger.error(f"File not found: {path}")
        return f"Error: File not found - {path}"
    
    content = path.read_text(encoding=SystemParameters.FileOps.ENCODING)
    logger.info(f"Read file: {path}")

    return content


def list_worskpaces() -> list:
    workspace = Path(WORKSPACE_DIR)

    if not workspace.exists():
        logger.error("Workspace directory do not exist.")

    
    files = list(workspace.rglob("*"))
    
    file_list = []

    for f in files:
        if f.is_file():
            size_mb = f.stat().st_size / (1024 * 1024)
            file_list.append(
                f"  {f.relative_to(workspace)} "
                f"({size_mb:.2f}MB)"
            )

    if not file_list:
        return "Workspace is empty."

    return "Workspace contents:\n" + "\n".join(file_list)

