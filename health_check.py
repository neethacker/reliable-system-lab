from datetime import datetime
from pathlib import Path

LOG_FILE = Path("system.log")


def write_start_log() -> None:
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    LOG_FILE.write_text(f"System started at {timestamp}\n", encoding="utf-8")


def main():
    write_start_log()
    print("System OK")


if __name__ == "__main__":
    main()
