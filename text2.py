import os
import secrets
import subprocess
import hashlib
import json
import sqlite3
import requests
import logging
from typing import List, Optional

# --- 修正：將敏感資訊移至環境變數 (避免 Hardcoded Credentials) ---
PASSWORD = os.getenv("APP_PASSWORD", "default_secure_pass")
API_KEY = os.getenv("APP_API_KEY", "default_secret_key")

# 設定日誌記錄，取代 print 偵錯
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# =========================
# SQL Injection 修正：使用參數化查詢
# =========================
def login(username, password):
    # 使用 context manager 自動關閉連線
    with sqlite3.connect("test.db") as conn:
        cursor = conn.cursor()
        # 修正：使用 ? 佔位符防止 SQL 注入
        query = "SELECT * FROM users WHERE username=? AND password=?"
        cursor.execute(query, (username, password))
        return cursor.fetchone() is not None

# =========================
# Command Injection 修正：不使用 shell=True 並改用串列傳參
# =========================
def ping_host(ip):
    try:
        # 修正：subprocess.run 搭配清單格式，避免指令注入
        subprocess.run(["ping", "-c", "1", ip], check=True, capture_output=True)
    except subprocess.CalledProcessError as e:
        logger.error(f"Ping failed: {e}")
    except FileNotFoundError:
        logger.error("Ping command not found.")

# =========================
# Weak Hash 修正：改用 SHA-256 (若為密碼建議用 bcrypt)
# =========================
def hash_password(password):
    # 修正：MD5 已不安全，改用 SHA-256
    return hashlib.sha256(password.encode()).hexdigest()

# =========================
# Predictable Random 修正：使用 secrets 模組
# =========================
def generate_token():
    # 修正：random.seed 會導致隨機數可被預測，secrets 才是密碼學安全
    return secrets.randbelow(9000) + 1000

# =========================
# Dangerous Pickle 修正：改用 JSON
# =========================
def load_user_data(file_path):
    # 修正：pickle 具有遠端執行程式碼風險，應改用 JSON
    if not os.path.exists(file_path):
        return {}
    with open(file_path, "r") as f:
        return json.load(f)

# =========================
# Division by Zero 修正：增加條件判斷
# =========================
def divide(a, b):
    if b == 0:
        logger.warning("Attempted division by zero.")
        return 0
    return a / b

# =========================
# Unused Variable & Duplicate Code 修正
# =========================
def calculate(a, b):
    # 修正：移除未使用的變數 z 與 x
    return a + b

def add_numbers(a, b):
    result = a + b
    logger.info(f"Result: {result}")
    return result

# 修正：刪除了重複的 add_numbers2 函數

# =========================
# Infinite Recursion 修正：增加終止條件
# =========================
def recursive(n):
    # 修正：必須有 Base Case 以免導致 Stack Overflow
    if n <= 0:
        return 0
    return recursive(n - 1)

# =========================
# Bare Except 修正：指定例外類別
# =========================
def safe_exception():
    try:
        return 1 / 0
    except ZeroDivisionError:
        logger.error("Handled division by zero error.")
        return None

# =========================
# Hardcoded URL 修正：使用 HTTPS 並增加 Timeout
# =========================
def call_api():
    url = "https://secure-api.com/data"
    try:
        # 修正：增加 timeout 以免程式永久掛起
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        return response.text
    except requests.RequestException as e:
        logger.error(f"API request failed: {e}")
        return ""

# =========================
# File Resource Leak 修正：使用 with 語句
# =========================
def read_file():
    if not os.path.exists("test.txt"):
        return ""
    # 修正：使用 with 確保檔案會被正確關閉
    with open("test.txt", "r") as f:
        return f.read()

# =========================
# Unsafe Eval 修正：改用 literal_eval
# =========================
import ast
def calculate_input(user_input):
    try:
        # 修正：eval() 非常危險，literal_eval 只允許處理字面量
        return ast.literal_eval(user_input)
    except (ValueError, SyntaxError):
        return None

# =========================
# None Comparison & Mutable Default 修正
# =========================
def check_none(value):
    # 修正：Python 中應使用 'is' 比對 None
    return value is None

def append_item(item, items=None):
    # 修正：避免使用 [] 作為預設參數（會導致數據在呼叫間持續存在）
    if items is None:
        items = []
    items.append(item)
    return items

# =========================
# Unreachable Code 修正
# =========================
def test_return():
    logger.info("This will now execute.")
    return True

# =========================
# Main
# =========================
if __name__ == "__main__":
    # 測試流程
    print(f"Login attempt: {login('admin', 'admin')}")
    ping_host("127.0.0.1")
    print(f"Password Hash: {hash_password('mypassword')}")
    print(f"Secure Token: {generate_token()}")
    safe_exception()
