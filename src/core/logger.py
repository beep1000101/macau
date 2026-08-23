import logging
from pathlib import Path

__all__ = ["configure_logging"]


def configure_logging(
    log_path: str | Path,
    level: int = logging.INFO,
) -> logging.Logger:
    """Configure application logging and return the root logger.

    Parameters
    ----------
    log_path : str or pathlib.Path
        File that receives log records.
    level : int, optional
        Minimum severity to record.

    Returns
    -------
    logging.Logger
        The configured root logger.
    """
    path = Path(log_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    logging.basicConfig(
        filename=path,
        level=level,
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
        force=True,
    )
    return logging.getLogger()
