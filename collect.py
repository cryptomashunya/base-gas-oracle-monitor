from web3 import Web3
import sqlite3
import time

RPC = "https://mainnet.base.org"
w3 = Web3(Web3.HTTPProvider(RPC))

conn = sqlite3.connect("gas.db")
cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS gas (
    ts INTEGER,
    base_fee REAL,
    priority REAL,
    max_fee REAL
)
""")

while True:
    try:
        block = w3.eth.get_block("latest")
        base_fee = block["baseFeePerGas"]
        tip = w3.eth.max_priority_fee
        max_fee = base_fee + tip

        cur.execute("INSERT INTO gas VALUES (?, ?, ?, ?)",
                    (int(time.time()), base_fee, tip, max_fee))
        conn.commit()
    except:
        pass
    time.sleep(5)
