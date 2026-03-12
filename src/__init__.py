"""
论文引用整理助手 (Paper Citation Assistant)

一个用于优化学术论文参考文献引用的Python工具包。

主要功能:
- 引用分析与统计
- PDF参考文献高亮标注
- 引用优化建议生成
"""

__version__ = "1.0.0"
__author__ = "ifyou1434358471-bot"
__license__ = "MIT"

from .citation_analyzer import CitationAnalyzer
from .pdf_highlighter import PDFHighlighter
from .report_generator import ReportGenerator

__all__ = [
    "CitationAnalyzer",
    "PDFHighlighter", 
    "ReportGenerator",
]
