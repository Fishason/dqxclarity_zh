import sqlite3
import json

# 连接到SQLite数据库
conn = sqlite3.connect('clarity_dialog.db')
cursor = conn.cursor()

# 创建表，如果表已存在则忽略
cursor.execute('''
CREATE TABLE IF NOT EXISTS m00_strings (
    ja TEXT PRIMARY KEY,
    en TEXT
)
''')

# 读取JSON文件
with open('glossary.json', 'r', encoding='utf-8') as file:
    glossary_data = json.load(file)

# 准备更新语句
update_stmt = '''
    INSERT INTO m00_strings (ja, en) VALUES (?, ?)
    ON CONFLICT(ja) DO UPDATE SET en=excluded.en;
'''

# 执行更新操作
updated_words = []  # 用于记录被替换的词语
for ja, en in m00_strings_data.items():
    cursor.execute(update_stmt, (ja, en))
    # 检查是否发生了替换
    if cursor.rowcount == 0:  # 如果rowcount为0，表示没有新行被插入，即发生了替换
        updated_words.append((ja, en))

# 提交事务
conn.commit()

# 打印被替换的词语
if updated_words:
    print("The following words were updated:")
    for word in updated_words:
        print(f"Japanese: {word[0]}, English: {word[1]}")
else:
    print("No words were updated.")

# 关闭连接
cursor.close()
conn.close()

print("Database updated successfully.")
