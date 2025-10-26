## 将大容量的知识拆分成分段

# 读取原始文件
def read_data(file_path) -> str:
    with open(file_path, 'r', encoding='utf-8') as f:
        return f.read()
# 获取所有文本分块
def get_chunks() -> list[str]:
    content = read_data('exp-data.txt')
    chunks = content.split('\n\n')
    
    # 判断是否为标题，如果为标题则与下一段进行融合，避免失去意义
    result = []
    header = ""
    for c in chunks:
        if c.startswith('#'):
            header += f"{c}\n"
        else:
            result.append(f"{header}{c}")
            header = ""
    
    return result