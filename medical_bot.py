import sqlite3
import sys

# 终端颜色代码 (让界面看起来更赛博朋克)
GREEN = "\033[92m"
CYAN = "\033[96m"
YELLOW = "\033[93m"
RED = "\033[91m"
RESET = "\033[0m"

class MedicalAI:
    def __init__(self, db_path):
        self.db_path = db_path
        self.conn = None
        self.connect()

    def connect(self):
        try:
            self.conn = sqlite3.connect(self.db_path)
            self.cursor = self.conn.cursor()
            print(f"{GREEN}[+] 医疗知识库加载成功！包含 360,960 条专家级数据。{RESET}")
        except Exception as e:
            print(f"{RED}[!] 数据库连接失败: {e}{RESET}")
            sys.exit(1)

    def search(self, keyword, limit=3):
        """
        核心检索算法：在题目(content)中模糊搜索关键字
        """
        print(f"\n{YELLOW}[*] 正在检索关于 '{keyword}' 的医疗知识...{RESET}")
        
        sql = """
            SELECT content, options, answer, analysis, subject, level 
            FROM question_bank 
            WHERE content LIKE ? 
            LIMIT ?
        """
        # %keyword% 表示包含该词
        self.cursor.execute(sql, (f'%{keyword}%', limit))
        results = self.cursor.fetchall()
        
        if not results:
            print(f"{RED}[-] 未找到相关内容，请尝试更换关键词（例如：把'脑梗'换成'脑卒中'）{RESET}")
            return

        print(f"{GREEN}[+] 找到 {len(results)} 条相关临床证据：{RESET}\n")
        
        for i, row in enumerate(results):
            content, options, answer, analysis, subject, level = row
            
            print(f"{CYAN}--- 证据 #{i+1} [{subject} / {level}] ---{RESET}")
            print(f"📄 {content.strip()}")
            print(f"🔹 {options.strip()}")
            print(f"{GREEN}✅ 专家答案: {answer}{RESET}")
            if analysis:
                print(f"💡 解析: {analysis.strip()}")
            print("-" * 50)

    def start(self):
        print(f"""
{CYAN}=========================================
    🏥 Medi-Board AI 离线问诊终端 v1.0
    🔐 Security Level: RED TEAM
    📚 Data Source: 360k+ Questions
========================================={RESET}
        """)
        while True:
            try:
                query = input(f"\n{YELLOW}请输入医疗关键词 (输入 'q' 退出) > {RESET}").strip()
                if query.lower() in ['q', 'quit', 'exit']:
                    print("Bye!")
                    break
                if not query:
                    continue
                
                # 执行检索
                self.search(query)
                
            except KeyboardInterrupt:
                print("\nBye!")
                break

if __name__ == "__main__":
    bot = MedicalAI("medical_exam.db")
    bot.start()
