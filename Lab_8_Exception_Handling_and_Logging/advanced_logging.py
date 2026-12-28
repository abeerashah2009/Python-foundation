import logging
import logging.handlers
import json
import sys
from pathlib import Path


class ApplicationLogger:
    def __init__(self, name="DataProcessor", log_dir="logs"):
        Path(log_dir).mkdir(exist_ok=True)
        self.logger = logging.getLogger(name)
        self.logger.setLevel(logging.DEBUG)
        self.logger.handlers.clear()
        self.logger.propagate = False

        debug = logging.FileHandler(Path(log_dir) / "debug.log", encoding="utf-8")
        debug.setLevel(logging.DEBUG)
        debug.setFormatter(logging.Formatter(
            "%(asctime)s %(levelname)s %(funcName)s:%(lineno)d %(message)s"))
        self.logger.addHandler(debug)

        errors = logging.FileHandler(Path(log_dir) / "errors.log", encoding="utf-8")
        errors.setLevel(logging.ERROR)
        errors.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(message)s"))
        self.logger.addHandler(errors)

        rotating = logging.handlers.RotatingFileHandler(
            Path(log_dir) / "app_rotating.log", maxBytes=1024 * 1024,
            backupCount=3, encoding="utf-8")
        rotating.setLevel(logging.INFO)
        self.logger.addHandler(rotating)

        console = logging.StreamHandler(sys.stdout)
        console.setLevel(logging.INFO)
        console.setFormatter(logging.Formatter("%(levelname)s: %(message)s"))
        self.logger.addHandler(console)


class DataProcessor:
    def __init__(self):
        self.logger = ApplicationLogger().logger
        self.processed_count = 0
        self.error_count = 0

    def process_json_file(self, filename):
        self.logger.info("Processing %s", filename)
        try:
            with open(filename, encoding="utf-8") as file:
                data = json.load(file)
            if not isinstance(data, (dict, list)):
                self.logger.warning("JSON root is not an object or list")
            self.processed_count += 1
            self.logger.info("Successfully processed %s", filename)
            return data
        except (OSError, json.JSONDecodeError):
            self.error_count += 1
            self.logger.exception("Failed to process %s", filename)
            raise
        finally:
            self.logger.debug("Finished attempt: %s", filename)

    def batch_process(self, filenames):
        results = []
        for filename in filenames:
            try:
                results.append({"filename": filename, "status": "success",
                                "data": self.process_json_file(filename)})
            except (OSError, json.JSONDecodeError) as error:
                results.append({"filename": filename, "status": "error",
                                "error": str(error)})
        self.logger.info("Batch complete: %s successful, %s errors",
                         self.processed_count, self.error_count)
        return results

    def get_statistics(self):
        return {"processed": self.processed_count, "errors": self.error_count}


if __name__ == "__main__":
    Path("log_sample.json").write_text('{"id": 1, "name": "Sample"}', encoding="utf-8")
    processor = DataProcessor()
    print(processor.batch_process(["log_sample.json", "missing.json"]))
    print(processor.get_statistics())
