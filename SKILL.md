---
name: paper-citation-assistant
description: |
  Optimize academic paper citation distribution, identify redundant references, 
  highlight cited content in PDFs, and generate detailed modification reports.
  Use when users need to reduce excessive citations (same reference cited 3+ times),
  highlight cited content in reference PDFs, or generate citation analysis reports
  for academic papers.
version: 1.0.0
allowed-tools: "Read, Write, Bash, Python"
license: MIT
---

# 📚 论文引用整理助手

## Purpose

This skill helps users optimize academic paper citations by:
1. Analyzing citation distribution across the paper
2. Identifying redundant references (cited 3+ times)
3. Highlighting cited content in reference PDFs
4. Generating detailed modification reports

## When to Use

| Situation | Action |
|-----------|--------|
| Same reference cited 3+ times | Analyze and suggest reducing to 1-2 citations |
| Need to highlight cited content in PDFs | Extract keywords and highlight in reference PDFs |
| Preparing for journal submission | Generate citation optimization report |
| Reviewing citation quality | Identify over-cited and under-cited references |

## Workflow

### Step 1: Analyze Paper

```
Input: Paper file (.docx or text)
Output: Citation statistics {ref_id: count, positions}
```

**Process:**
1. Extract all citations matching pattern `\[\d+\]`
2. Count occurrences per reference
3. Identify chapter/section for each citation

### Step 2: Generate Recommendations

**Decision Table for Citation Retention:**

| Location Type | Priority | Action |
|---------------|----------|--------|
| Core concept definition (理论支撑) | ⭐⭐⭐ Must Keep | Always retain |
| Methodology section (研究方法) | ⭐⭐⭐ Must Keep | Always retain |
| Data analysis support | ⭐⭐ Should Keep | Retain if unique |
| Background introduction | ⭐ Optional | Can remove if redundant |
| Conclusion summary | ⭐ Optional | Minimize citations |

**Reduction Rules:**
- References cited 7+ times → Reduce to **2**
- References cited 3-6 times → Reduce to **1-2**
- References cited 1-2 times → Keep as is
- References cited 0 times → Remove from bibliography

### Step 3: Highlight PDFs

```
Input: Reference PDF files + Keywords
Output: Highlighted PDFs with cited content marked
```

**Highlight Strategy:**
1. Extract 3-5 key phrases from each citation context
2. Search for these phrases in corresponding PDF
3. Apply yellow highlight to matching text
4. Save as `[highlighted]original_name.pdf`

### Step 4: Generate Report

**Report Sections:**
1. Executive Summary (total refs, total citations, reduction rate)
2. Citation Distribution Table
3. Detailed Recommendations (priority: High/Medium/Low)
4. Modification Checklist

## Output Format

### Citation Analysis Report

```markdown
# 引用分析报告

## 摘要
- 文献总数: X篇
- 引用总数: Y次 → 优化后 Z次
- 精简率: XX%

## 引用分布
| 文献 | 当前 | 建议 | 优先级 |
|------|------|------|--------|
| [1] | 3次 | 1次 | 中 |
| [2] | 7次 | 2次 | 高 |

## 修改位置
- [2.2节] 删除 [1] 的重复引用
- [6.1节] 删除 [2] 的重复引用
```

## Examples

### Example 1: High-Frequency Citation

**Input:**
```
Paper text contains [2] cited 7 times in:
- Introduction: [2]
- Section 1.1: [2][5]
- Section 2.3: [2][3]
- Section 5: [2]
- Section 6.1: [2]
- Section 6.2: [2]
- Section 7.1: [2][3]
```

**Recommendation:**
- **Keep:** Introduction (first mention), Section 6.2 (key insight)
- **Remove:** All other 5 occurrences
- **Result:** 7 citations → 2 citations

### Example 2: PDF Highlighting

**Input:**
```
Reference: [1] 李晓黎 - 文化景观理论
Keywords from citation context: "文化景观是持续演进的", "物质景观环境"
```

**Process:**
1. Open `[1]李晓黎.pdf`
2. Search for "文化景观是持续演进的"
3. Highlight found text in yellow
4. Save as `[highlighted][1]李晓黎.pdf`

## Constraints & Limitations

### File Format Support

| Format | Read | Write | Notes |
|--------|------|-------|-------|
| .docx | ✅ Yes | ❌ No | Requires python-docx |
| .doc | ✅ Yes* | ❌ No | *Requires Windows + Office |
| .txt | ✅ Yes | ❌ No | Plain text |
| PDF | ✅ Yes | ✅ Yes | Highlight only, requires PyMuPDF |

### Known Limitations

1. **Chinese PDF Search**: May fail with scanned PDFs or unusual encodings
   - **Workaround:** Use shorter search terms (10-20 characters)
   
2. **Word Document Extraction**: 
   - .docx: Reliable
   - .doc: Requires Windows environment
   
3. **Citation Pattern**: Only supports `[number]` format
   - Does NOT support author-year format (Smith, 2020)

## Gotchas

### ❌ DO NOT

1. **Don't highlight entire paragraphs** - Only specific cited content
2. **Don't remove all citations from a reference** - Keep at least 1
3. **Don't modify original PDFs** - Always save as new file
4. **Don't assume citation quality** - Always analyze context before recommending removal

### ✅ DO

1. **Preserve theoretical citations** - Core concepts need support
2. **Keep method section citations** - Methodology needs attribution
3. **Use batch processing** - Process all PDFs in one command
4. **Generate backup reports** - Save analysis before making changes

## Tool Usage

### Python Scripts

```python
# Citation Analysis
from src.citation_analyzer import CitationAnalyzer
analyzer = CitationAnalyzer(file_path="paper.docx")
stats = analyzer.analyze()
report = analyzer.generate_report(max_citations=2)

# PDF Highlighting
from src.pdf_highlighter import PDFHighlighter
highlighter = PDFHighlighter(input_dir="refs/", output_dir="highlighted/")
results = highlighter.highlight_batch(keywords_map)

# Report Generation
from src.report_generator import ReportGenerator
generator = ReportGenerator()
report = generator.generate_markdown(stats, recommendations)
```

### CLI Commands

```bash
# Analyze paper
python -m src.citation_analyzer --paper "论文.docx" --max 2 --output report.md

# Highlight PDFs
python -m src.pdf_highlighter -i "参考文献/" -k "关键词1" "关键词2" -o "高亮版/"
```

## File Structure

```
paper-citation-assistant/
├── src/
│   ├── citation_analyzer.py      # Core: Analyze citations
│   ├── pdf_highlighter.py        # Core: Highlight PDFs
│   └── report_generator.py       # Utility: Generate reports
├── docs/
│   └── SKILL.md                  # This file
├── examples/
│   └── example_usage.py          # Usage examples
└── tests/
    └── test_citation_analyzer.py # Unit tests
```

## Integration Notes

### With Zotero/Mendeley

1. Export bibliography as text
2. Save reference PDFs to `references/` folder
3. Run analysis and highlighting
4. Import highlighted PDFs back to reference manager

### With Overleaf

1. Download .tex source
2. Extract `

## Related Resources

- GitHub: https://github.com/ifyou1434358471-bot/paper-citation-assistant
- Documentation: `docs/SKILL.md`
- Examples: `examples/example_usage.py`

---

**Version**: 1.0.0  
**Last Updated**: 2026-03-12  
**License**: MIT
