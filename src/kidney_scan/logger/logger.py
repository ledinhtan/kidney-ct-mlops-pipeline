import os
import sys
import logging
from logging.handlers import RotatingFileHandler

# Tạo thư mục logs
LOG_DIR = "logs"
os.makedirs(LOG_DIR, exist_ok=True)

# Format log chi tiết
LOG_FORMAT = "[%(asctime)s] [%(levelname)s] [%(name)s:%(module)s:%(lineno)d] [PID:%(process)d][T:%(thread)d] %(message)s"

# Cấu hình logging
def setup_logger(name="MLOpsProject"):
    logger = logging.getLogger(name)
    logger.setLevel(logging.DEBUG)
    
    # Tránh duplicate handlers khi import nhiều lần
    if logger.hasHandlers():
        return logger
    
    # File handler (tất cả log)
    file_handler = RotatingFileHandler(
        filename=os.path.join(LOG_DIR, "app.log"),
        maxBytes=10*1024*1024,  # 10MB
        backupCount=5, # Giữ lại 5 file cũ
        encoding='utf-8',
        delay=True
    )
    file_handler.setLevel(logging.DEBUG)
    file_handler.setFormatter(logging.Formatter(LOG_FORMAT))
    
    # Error file handler (chỉ lỗi)
    error_handler = RotatingFileHandler(
        filename=os.path.join(LOG_DIR, "error.log"),
        maxBytes=5*1024*1024,
        backupCount=3,
        encoding='utf-8',
        delay=True
    )
    error_handler.setLevel(logging.ERROR)
    error_handler.setFormatter(logging.Formatter(LOG_FORMAT))
    
    # Console handler
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setLevel(logging.INFO)
    console_handler.setFormatter(logging.Formatter("[%(asctime)s] %(levelname)s: %(message)s"))
    
    logger.addHandler(file_handler)
    logger.addHandler(error_handler)
    logger.addHandler(console_handler)
    
    # Log thông tin khởi tạo
    logger.info(f"✓ Logging initialised. Log directory: {os.path.abspath(LOG_DIR)}")
    
    return logger

# Global logger instance
logger = setup_logger()