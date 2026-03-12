# 📚 Paper Citation Assistant

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![Skill Compatible](https://img.shields.io/badge/Claude%20Code-Skill-green.svg)](https://github.com/ifyou1434358471-bot/paper-citation-assistant)

> Optimize academic paper citations, reduce redundancy, and highlight cited content in reference PDFs

## ✨ Features

| Feature | Description |
|---------|-------------|
| 📊 **Citation Analysis** | Auto-detect and count all `[number]` citations in papers |
| 🔍 **Redundancy Detection** | Identify over-cited references (3+ times) |
| 💡 **Smart Recommendations** | Suggest optimal citation distribution (max 2 per reference) |
| 🖍️ **PDF Highlighting** | Auto-highlight cited content in reference PDFs |
| 📝 **Report Generation** | Export detailed modification reports in Markdown |

## 🚀 Quick Start

### Installation

```bash
# Clone repository
git clone https://github.com/ifyou1434358471-bot/paper-citation-assistant.git
cd paper-citation-assistant

# Install dependencies
pip install -r requirements.txt
```

### Basic Usage

**CLI Mode:**
```bash
# Analyze paper citations
python -m src.citation_analyzer \
  --paper "manuscript.docx" \
  --max 2 \
  --output report.md

# Highlight reference PDFs
python -m src.pdf_highlighter \
  --input "references/" \
  --keywords "文化景观" "乡村更新" "产业融合" \
  --output "highlighted/"
```

**Python Mode:**
```python
from src.citation_analyzer import CitationAnalyzer
from src.pdf_highlighter import PDFHighlighter

# 1. Analyze
analyzer = CitationAnalyzer(file_path="论文.docx")
stats = analyzer.analyze()
recommendations = analyzer.generate_recommendations(max_citations=2)

# 2. Highlight PDFs
highlighter = PDFHighlighter("参考文献/", "高亮版/")
results = highlighter.highlight_batch({
    "文献1.pdf": ["关键词1", "关键词2"],
    "文献2.pdf": ["关键词3"],
})

# 3. Generate report
report = analyzer.generate_report()
print(report)
```

## 📋 Use Cases

### Use Case 1: Journal Submission Preparation

**Problem:** Paper has 20 total citations, with [2] cited 7 times

**Solution:**
```python
analyzer = CitationAnalyzer(file_path="paper.docx")
stats = analyzer.analyze()
# Output: [2] appears 7 times across 7 sections

recommendations = analyzer.generate_recommendations(max_citations=2)
# Output: Reduce [2] from 7 to 2 citations
```

**Result:** Total citations reduced from 20 → 7 (65% reduction)

### Use Case 2: Reference PDF Organization

**Problem:** Need to highlight cited content in 10 reference PDFs

**Solution:**
```python
keywords_map = {
    "[1]Theory.pdf": ["core concept", "definition"],
    "[2]Method.pdf": ["methodology", "approach"],
    # ... more files
}

highlighter = PDFHighlighter("refs/", "highlighted/")
results = highlighter.highlight_batch(keywords_map)
```

**Result:** All PDFs processed, cited content highlighted in yellow

## 📊 Optimization Strategy

### Citation Retention Priority

| Location Type | Priority | Keep? |
|--------------|----------|-------|
| Core concept definition (理论支撑) | ⭐⭐⭐ Critical | **Must keep** |
| Methodology section (研究方法) | ⭐⭐⭐ Critical | **Must keep** |
| Data analysis support | ⭐⭐ High | Keep if unique |
| Background introduction | ⭐ Medium | Can reduce |
| Conclusion summary | ⭐ Medium | Minimize |

### Reduction Rules

| Current Citations | Recommended | Action |
|-------------------|-------------|--------|
| 7+ | 2 | High priority reduction |
| 3-6 | 1-2 | Medium priority |
| 1-2 | 1-2 | Keep as-is |
| 0 | 0 | Remove from bibliography |

## 🛠️ Architecture

```
paper-citation-assistant/
├── src/
│   ├── citation_analyzer.py      # Core: Extract & analyze citations
│   ├── pdf_highlighter.py        # Core: Search & highlight PDFs
│   └── report_generator.py       # Utility: Generate reports
├── SKILL.md                      # Skill definition for Claude Code
├── README.md                     # This file
└── examples/                     # Usage examples
```

### Module Responsibilities

| Module | Input | Output | Key Function |
|--------|-------|--------|--------------|
| `citation_analyzer` | Paper (.docx/.txt) | Statistics & recommendations | `analyze()` |
| `pdf_highlighter` | PDFs + keywords | Highlighted PDFs | `highlight_batch()` |
| `report_generator` | Statistics | Markdown/HTML report | `generate_markdown()` |

## 🔧 Advanced Configuration

### Custom Highlight Color

```python
from src.pdf_highlighter import PDFHighlighter

# Available colors: yellow, green, blue, red
highlighter = PDFHighlighter(
    input_dir="refs/",
    output_dir="output/",
    highlight_color=(0, 1, 0)  # Green
)
```

### Batch Processing with ThreadPool

```python
from concurrent.futures import ThreadPoolExecutor
from src.pdf_highlighter import PDFHighlighter

highlighter = PDFHighlighter("refs/", "output/")

with ThreadPoolExecutor(max_workers=4) as executor:
    futures = [
        executor.submit(highlighter.highlight_file, pdf, keywords)
        for pdf in pdf_files
    ]
```

## 📖 Documentation

| Document | Description |
|----------|-------------|
| [SKILL.md](SKILL.md) | Complete skill definition with workflows |
| [docs/SKILL.md](docs/SKILL.md) | Extended documentation |
| [examples/example_usage.py](examples/example_usage.py) | Code examples |
| [tests/](tests/) | Unit tests |

## 🧪 Testing

```bash
# Run all tests
pytest tests/

# Run with coverage
pytest --cov=src tests/

# Generate HTML report
pytest --cov=src --cov-report=html tests/
```

## 🚧 Limitations

| Limitation | Workaround |
|------------|------------|
| Only supports `[number]` citations | Use author-year papers need manual processing |
| Chinese PDF search may fail | Use shorter keywords (10-20 chars) |
| .doc requires Windows | Convert to .docx first |

## 🤝 Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the [MIT License](LICENSE)

## 🙏 Acknowledgments

- Inspired by academic paper writing workflows
- Built for researchers and students
- Compatible with Claude Code Skills system

## 🔗 Links

- **GitHub**: https://github.com/ifyou1434358471-bot/paper-citation-assistant
- **Issues**: https://github.com/ifyou1434358471-bot/paper-citation-assistant/issues
- **Skill Marketplace**: Compatible with [skillsmp.com](https://skillsmp.com)

---

**If this project helps you, please give it a ⭐ Star!**