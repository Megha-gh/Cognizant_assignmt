import logging
from pathlib import Path


def configure_logging() -> None:
    logs_dir = Path(__file__).resolve().parents[1] / "logs"
    logs_dir.mkdir(parents=True, exist_ok=True)

    formatter = logging.Formatter("%(asctime)s %(levelname)s %(name)s %(message)s")
    named_handlers = {
        "banking.app": logs_dir / "app.log",
        "banking.account": logs_dir / "account.log",
        "banking.transaction": logs_dir / "transaction.log",
        "banking.customer": logs_dir / "customer.log",
        "banking.view": logs_dir / "view.log",
    }

    for logger_name, log_file in named_handlers.items():
        logger = logging.getLogger(logger_name)
        logger.setLevel(logging.INFO)
        if not any(
            isinstance(handler, logging.FileHandler)
            and Path(handler.baseFilename).resolve() == log_file.resolve()
            for handler in logger.handlers
        ):
            handler = logging.FileHandler(log_file, encoding="utf-8")
            handler.setFormatter(formatter)
            logger.addHandler(handler)


