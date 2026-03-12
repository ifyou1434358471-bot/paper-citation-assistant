# 🤖 Paper Citation Assistant Skill

## 技能概述

**名称**: 论文引用整理助手  
**版本**: 1.0.0  
**语言**: Python 3.8+  
**许可证**: MIT

> 智能分析学术论文引用分布，优化参考文献冗余，自动生成高亮标注PDF

---

## 🎯 核心能力

### 1. 引用分布分析
- 自动提取论文中的所有引用标注 `[数字]`
- 统计每篇文献的引用次数和出现位置
- 识别重复引用和过度引用问题

### 2. 优化建议生成
- 基于学术规范提供引用精简方案
- 遵循"每篇文献最多2次"原则
- 区分高/中/低优先级处理建议

### 3. PDF高亮标注
- 在参考文献PDF中自动标注被引用内容
- 支持批量处理多个PDF文件
- 可自定义高亮颜色（黄/绿/蓝/红）

### 4. 报告自动生成
- 输出Markdown格式分析报告
- 包含修改前后对比表
- 提供具体的修改位置建议

---

## 📋 工作流程

```
┌─────────────────────────────────────────────────────────┐
│                    论文引用整理流程                      │
├─────────────────────────────────────────────────────────┤
│                                                          │
│  ┌──────────┐    ┌──────────┐    ┌──────────┐         │
│  │ 1.读取   │───▶│ 2.分析   │───▶│ 3.生成   │         │
│  │   论文   │    │   引用   │    │   建议   │         │
│  └──────────┘    └──────────┘    └──────────┘         │
│        │                              │                │
│        ▼                              ▼                │
│  ┌──────────┐                 ┌──────────┐            │
│  │ 4.高亮   │◀────────────────│ 5.输出   │            │
│  │   PDF    │                 │   报告   │            │
│  └──────────┘                 └──────────┘            │
│                                                          │
└─────────────────────────────────────────────────────────┘
```

### 详细步骤

#### 步骤1: 论文文本提取
```python
analyzer = CitationAnalyzer(file_path="论文.docx")
text = analyzer.text  # 提取纯文本
```

#### 步骤2: 引用统计
```python
stats = analyzer.analyze()
# 输出: {"1": CitationStat(ref_id="1", count=3, ...), ...}
```

#### 步骤3: 生成优化建议
```python
recommendations = analyzer.generate_recommendations(max_citations=2)
```

#### 步骤4: PDF高亮标注
```python
highlighter = PDFHighlighter(input_dir="参考文献/", output_dir="高亮版/")
highlighter.highlight_batch(keywords_map)
```

#### 步骤5: 生成报告
```python
generator = ReportGenerator(title="引用分析报告")
report = generator.generate_markdown(stats, recommendations)
```

---

## 🛠️ 技术实现

### 模块架构

```
paper-citation-assistant/
├── src/
│   ├── __init__.py              # 包初始化
│   ├── citation_analyzer.py     # 引用分析器 ★核心
│   ├── pdf_highlighter.py       # PDF高亮器 ★核心
│   └── report_generator.py      # 报告生成器
└── docs/
    └── SKILL.md                 # 本文档
```

### 核心类说明

#### `CitationAnalyzer`
```python
class CitationAnalyzer:
    """引用分析器"""
    
    def __init__(self, text: str = None, file_path: str = None)
    def analyze() -> Dict[str, CitationStat]
    def generate_recommendations(max_citations: int = 2) -> List[Dict]
    def generate_report(max_citations: int = 2) -> str
```

#### `PDFHighlighter`
```python
class PDFHighlighter:
    """PDF高亮标注器"""
    
    def __init__(self, input_dir: str, output_dir: str = None, 
                 highlight_color: Tuple = (1, 1, 0))
    def highlight_file(pdf_path: str, keywords: List[str]) -> Dict
    def highlight_batch(keywords_map: Dict[str, List[str]]) -> List[Dict]
    def highlight_all(keywords: List[str], pattern: str = "*.pdf") -> List[Dict]
```

#### `ReportGenerator`
```python
class ReportGenerator:
    """报告生成器"""
    
    def __init__(self, title: str = "论文引用分析报告")
    def generate_markdown(citation_stats: Dict, recommendations: List[Dict]) -> str
    def generate_html(citation_stats: Dict, recommendations: List[Dict]) -> str
    def save_report(content: str, output_path: str)
```

---

## 📊 优化策略

### 引用保留优先级

| 优先级 | 位置类型 | 示例 | 保留建议 |
|:------:|----------|------|----------|
| ⭐⭐⭐ | 理论支撑 | 核心概念界定 | **必须保留** |
| ⭐⭐⭐ | 方法学 | 研究方法说明 | **必须保留** |
| ⭐⭐ | 数据分析 | 研究发现支持 | 建议保留 |
| ⭐ | 背景介绍 | 研究背景综述 | 可酌情删除 |
| ⭐ | 结论总结 | 结论段落 | 建议精简 |

### 删除原则

1. **同章重复**: 同一章节内多次引用同一文献，保留首次
2. **结论精简**: 结论部分避免具体引用标注
3. **零引删除**: 参考文献列表中正文未引用的条目应删除
4. **冗余清理**: 引用3次以上的文献精简至2次以内

### 高亮标注策略

```python
# 高亮关键词选择策略
keywords = [
    "核心理论定义",      # 优先
    "关键观点陈述",      # 优先
    "重要数据出处",      # 次要
    "方法论描述",        # 优先
]
```

---

## 💡 使用示例

### 示例1: 基础分析

```python
from paper_citation_assistant import CitationAnalyzer

# 创建分析器
analyzer = CitationAnalyzer(file_path="我的论文.docx")

# 分析引用
stats = analyzer.analyze()

# 打印统计
for ref_id, stat in stats.items():
    print(f"[{ref_id}] {stat.author}: {stat.count}次")
```

### 示例2: 完整流程

```python
from paper_citation_assistant import (
    CitationAnalyzer, PDFHighlighter, ReportGenerator
)

# 1. 分析引用
analyzer = CitationAnalyzer(file_path="论文.docx")
stats = analyzer.analyze()
recommendations = analyzer.generate_recommendations(max_citations=2)

# 2. 高亮PDF
keywords_map = {
    "文献1.pdf": ["文化景观", "人文环境"],
    "文献2.pdf": ["乡村更新", "城郊村"],
}

highlighter = PDFHighlighter("参考文献/", "高亮版/")
results = highlighter.highlight_batch(keywords_map)

# 3. 生成报告
generator = ReportGenerator("引用优化报告")
report = generator.generate_markdown(stats, recommendations)
generator.save_report(report, "output/report.md")
```

### 示例3: 命令行使用

```bash
# 分析引用
python -m src.citation_analyzer --paper "论文.docx" --max 2 --output report.md

# 高亮PDF
python -m src.pdf_highlighter \
    --input "参考文献/" \
    --keywords "产业融合" "乡村更新" "文化景观" \
    --color yellow \
    --output "高亮版/"
```

---

## 🔧 高级配置

### 自定义高亮颜色

```python
from src.pdf_highlighter import PDFHighlighter

# 定义颜色
YELLOW = (1, 1, 0)      # 黄色（默认）
GREEN = (0, 1, 0)       # 绿色
BLUE = (0, 0.5, 1)      # 蓝色
RED = (1, 0, 0)         # 红色

highlighter = PDFHighlighter(
    input_dir="refs/",
    highlight_color=GREEN  # 使用绿色高亮
)
```

### 批量处理配置

```python
# 配置不同文献的高亮关键词
keywords_config = {
    "[1]李晓黎.pdf": [
        "文化景观是持续演进的",
        "物质景观环境",
        "故事情节、神话传说"
    ],
    "[2]蒋姣龙.pdf": [
        "近郊乡村应当摆脱",
        "城市附属品",
        "主动转型"
    ],
    # ...
}

highlighter.highlight_batch(keywords_config)
```

---

## 📈 性能优化

### 处理大文件

```python
# 对于大型PDF，分页处理
highlighter = PDFHighlighter("refs/")

for pdf_file in Path("refs/").glob("*.pdf"):
    # 逐个处理，避免内存溢出
    result = highlighter.highlight_file(
        str(pdf_file),
        keywords=["关键句1", "关键句2"]
    )
    print(f"处理完成: {result['output']}")
```

### 并行处理

```python
from concurrent.futures import ThreadPoolExecutor

# 多线程处理多个PDF
with ThreadPoolExecutor(max_workers=4) as executor:
    futures = []
    for pdf_file in pdf_files:
        future = executor.submit(
            highlighter.highlight_file,
            str(pdf_file),
            keywords
        )
        futures.append(future)
```

---

## 🐛 故障排除

### 常见问题

#### 1. PDF无法打开
```
错误: cannot open broken document
解决: 使用PDF修复工具或重新生成PDF
```

#### 2. 文本搜索失败
```
问题: PDF为扫描版，无法搜索文本
解决: 使用OCR工具转换为可搜索PDF
```

#### 3. 编码问题（中文）
```
问题: 中文PDF搜索失败
解决: 使用短关键词片段（10-20字符）
```

### 调试模式

```python
import logging

# 启用调试日志
logging.basicConfig(level=logging.DEBUG)

analyzer = CitationAnalyzer(file_path="论文.docx")
# 将输出详细处理信息
```

---

## 🤝 集成与扩展

### 与其他工具集成

```python
# 与Zotero集成
import requests

def fetch_zotero_metadata(item_key):
    """从Zotero获取文献元数据"""
    url = f"https://api.zotero.org/users/{user_id}/items/{item_key}"
    response = requests.get(url)
    return response.json()

# 与Overleaf集成
# 通过Git同步生成的报告
```

### 自定义扩展

```python
# 扩展CitationAnalyzer
class MyCitationAnalyzer(CitationAnalyzer):
    def custom_analysis(self):
        """添加自定义分析逻辑"""
        stats = self.analyze()
        # 自定义处理...
        return stats
```

---

## 📚 学术规范参考

### 引用规范（GB/T 7714-2015）

- 同一文献多次引用，首次完整标注，后续可用"同上"
- 结论段落避免堆砌引用
- 参考文献列表应与正文引用一一对应

### 期刊投稿建议

- **CSSCI期刊**: 建议每篇文献引用不超过2次
- **SCI/SSCI期刊**: 关注引用密度，避免self-citation过高
- **学位论文**: 可适当放宽，但需保持引用分布均匀

---

## 📝 更新日志

### v1.0.0 (2026-03-12)
- ✨ 初始版本发布
- ✨ 支持Word文档读取（.doc/.docx）
- ✨ PDF自动高亮标注
- ✨ 生成Markdown/HTML报告
- ✨ 命令行工具支持

### 计划功能
- [ ] 支持LaTeX文档
- [ ] 集成Zotero/Mendeley
- [ ] AI智能摘要生成
- [ ] Web可视化界面

---

## 👨‍💻 开发团队

- **作者**: ifyou1434358471-bot
- **贡献者**: 欢迎提交PR
- **项目主页**: https://github.com/ifyou1434358471-bot/paper-citation-assistant

---

## 📄 许可证

本项目采用 [MIT License](../LICENSE) 开源许可证

---

**如果这个项目对您有帮助，请给个 ⭐ Star！**
