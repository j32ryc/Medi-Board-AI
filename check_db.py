import sqlite3

# 连接数据库
db_path = "medical_exam.db"
conn = sqlite3.connect(db_path)
cursor = conn.cursor()

print(f"🔍 正在检查数据库: {db_path}...\n")

# 1. 获取所有表名
cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
tables = cursor.fetchall()

if not tables:
    print("❌ 数据库是空的，找不到任何表！")
else:
    for table_name in tables:
        t_name = table_name[0]
        print(f"✅ 发现数据表: [{t_name}]")
        
        # 2. 获取该表的列名（字段结构）
        cursor.execute(f"PRAGMA table_info({t_name})")
        columns = cursor.fetchall()
        col_names = [col[1] for col in columns]
        print(f"   📋 字段: {col_names}")
        
        # 3. 统计数据量
        cursor.execute(f"SELECT COUNT(*) FROM {t_name}")
        count = cursor.fetchone()[0]
        print(f"   📊 数据量: {count} 条")
        
        # 4. 随机打印一条数据看看样子
        print("   👀 数据预览 (第一条):")
        cursor.execute(f"SELECT * FROM {t_name} LIMIT 1")
        row = cursor.fetchone()
        print(f"      {row}\n")

conn.close()

