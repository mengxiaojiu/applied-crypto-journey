# freq_counter.py：统计英文文本中每个字母出现的频率

input_file = "sample.txt"
output_file = "freq_result.txt"

# 1. 读取文件内容（统一转成小写，方便统计）
with open(input_file, "r", encoding="utf-8") as f:
    text = f.read().lower()

# 2. 用字典统计每个英文字母出现的次数
counts = {}
for char in text:
    if char.isalpha():  # 只统计英文字母，忽略空格和标点
        counts[char] = counts.get(char, 0) + 1

# 3. 按出现次数从高到低排序
sorted_counts = sorted(counts.items(), key=lambda x: x[1], reverse=True)

# 4. 把结果写入新文件，并同步打印到屏幕上
with open(output_file, "w", encoding="utf-8") as f:
    for letter, count in sorted_counts:
        line = f"{letter}: {count}\n"
        f.write(line)
        print(line, end="")

print(f"\n统计完成！结果已保存到 {output_file}")