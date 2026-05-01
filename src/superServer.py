import time
import random

# Configuramos los parámetros del "caos"
LOG_FILE = "access.log"
BATCH_SIZE = 100  # Cuántas líneas escribe de golpe
INTERVAL = 1      # Cada cuántos segundos

METHODS = ["GET", "POST", "PUT", "DELETE"]
PATHS = ["/api/v1/login", "/api/v1/user", "/shop/checkout", "/admin/dashboard", "/posts/123"]
STATUS_CODES = [200, 201, 400, 401, 403, 404, 500]
LEVELS = ["INFO", "WARN", "ERROR"]

print(f"Generando logs en {LOG_FILE}... (Ctrl+C para parar)")

with open(LOG_FILE, "a") as f:
    while True:
        for _ in range(BATCH_SIZE):
            ts = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
            level = random.choice(LEVELS)
            method = random.choice(METHODS)
            path = random.choice(PATHS)
            code = random.choice(STATUS_CODES)
            
            # Formato: TIMESTAMP - LEVEL - METHOD - PATH - CODE
            log_line = f"{ts} - {level} - {method} - {path} - {code}\n"
            f.write(log_line)
        
        f.flush()  # Forzamos que se escriba en el disco AHORA
        time.sleep(INTERVAL)