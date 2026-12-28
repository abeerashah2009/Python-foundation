import json
import logging
from pathlib import Path

logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    handlers=[logging.FileHandler("application.log", encoding="utf-8"),
              logging.StreamHandler()]
)
logger = logging.getLogger(__name__)


def process_file_with_logging(filename):
    logger.info("Processing %s", filename)
    try:
        content = Path(filename).read_text(encoding="utf-8")
        try:
            return json.loads(content)
        except json.JSONDecodeError:
            logger.warning("%s is plain text, not JSON", filename)
            return content
    except FileNotFoundError:
        logger.error("File not found: %s", filename)
        raise
    except Exception:
        logger.exception("Unexpected processing error")
        raise
    finally:
        logger.info("Finished attempt: %s", filename)


if __name__ == "__main__":
    Path("sample.json").write_text('{"message": "Hello"}', encoding="utf-8")
    Path("sample.txt").write_text("Plain text sample", encoding="utf-8")
    for name in ["sample.json", "sample.txt", "missing.txt"]:
        try:
            print(process_file_with_logging(name))
        except FileNotFoundError:
            pass
