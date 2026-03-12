#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
引用分析器模块

用于分析论文中的参考文献引用分布，识别重复引用，
并提供优化建议。
"""

import re
from typing import Dict, List, Tuple, Optional
from collections import defaultdict
from dataclasses import dataclass


@dataclass
class CitationStat:
    """引用统计信息"""
    ref_id: str           # 引用编号
    author: str           # 作者
    title: str            # 标题
    count: int            # 引用次数
    positions: List[Tuple[str, int]]  # (章节, 出现次数)
    
    def __str__(self):
        return f"[{self.ref_id}] {self.author} - 引用{self.count}次"


class CitationAnalyzer:
    """
    引用分析器
    
    分析论文文本中的引用分布，生成统计报告和优化建议。
    
    Attributes:
        text (str): 论文文本内容
        citations (Dict[str, CitationStat]): 引用统计字典
    """
    
    def __init__(self, text: str = None, file_path: str = None):
        """
        初始化分析器
        
        Args:
            text: 论文文本内容
            file_path: 论文文件路径(.doc/.docx)
        """
        self.text = text
        self.file_path = file_path
        self.citations: Dict[str, CitationStat] = {}
        
        if file_path and not text:
            self.text = self._load_text(file_path)
    
    def _load_text(self, file_path: str) -> str:
        """
        从文件加载文本
        
        Args:
            file_path: 文件路径
            
        Returns:
            文本内容
        """
        if file_path.endswith('.docx'):
            try:
                import docx2txt
                return docx2txt.process(file_path)
            except ImportError:
                raise ImportError("请安装 docx2txt: pip install docx2txt")
        elif file_path.endswith('.doc'):
            # Windows下尝试使用win32com
            try:
                return self._load_doc_win32(file_path)
            except:
                raise NotImplementedError(".doc文件需要Windows环境和Office软件")
        else:
            with open(file_path, 'r', encoding='utf-8') as f:
                return f.read()
    
    def _load_doc_win32(self, file_path: str) -> str:
        """使用win32com加载.doc文件"""
        try:
            import win32com.client
            word = win32com.client.Dispatch('Word.Application')
            word.Visible = False
            doc = word.Documents.Open(file_path)
            text = doc.Content.Text
            doc.Close()
            word.Quit()
            return text
        except Exception as e:
            raise Exception(f"无法读取.doc文件: {e}")
    
    def analyze(self) -> Dict[str, CitationStat]:
        """
        分析引用分布
        
        Returns:
            引用统计字典 {引用编号: CitationStat}
        """
        if not self.text:
            raise ValueError("没有可分析的文本")
        
        # 匹配 [数字] 格式的引用
        pattern = r'\[(\d+)\]'
        matches = re.finditer(pattern, self.text)
        
        citation_counts = defaultdict(lambda: {"count": 0, "positions": []})
        
        for match in matches:
            ref_id = match.group(1)
            citation_counts[ref_id]["count"] += 1
            
            # 获取上下文位置（简化版：获取段落标题）
            context = self._get_context(match.start())
            citation_counts[ref_id]["positions"].append(context)
        
        # 转换为CitationStat对象
        self.citations = {}
        for ref_id, data in citation_counts.items():
            self.citations[ref_id] = CitationStat(
                ref_id=ref_id,
                author="",  # 需要后续填充
                title="",
                count=data["count"],
                positions=data["positions"]
            )
        
        return self.citations
    
    def _get_context(self, position: int) -> Tuple[str, int]:
        """
        获取引用位置的上下文
        
        Args:
            position: 文本位置
            
        Returns:
            (章节标题, 行号)
        """
        # 获取前后100字符作为上下文
        start = max(0, position - 100)
        end = min(len(self.text), position + 100)
        context = self.text[start:end]
        
        # 尝试识别章节（简化处理）
        section = "正文"
        if "引言" in context or "1 " in context[:20]:
            section = "引言"
        elif "结论" in context or "总结" in context:
            section = "结论"
        
        return (section, 0)
    
    def generate_recommendations(self, max_citations: int = 2) -> List[Dict]:
        """
        生成优化建议
        
        Args:
            max_citations: 每篇文献最大引用次数
            
        Returns:
            优化建议列表
        """
        if not self.citations:
            self.analyze()
        
        recommendations = []
        
        for ref_id, stat in self.citations.items():
            if stat.count > max_citations:
                rec = {
                    "ref_id": ref_id,
                    "current": stat.count,
                    "recommended": max_citations,
                    "action": "精简",
                    "priority": "高" if stat.count > 5 else "中"
                }
            elif stat.count == 0:
                rec = {
                    "ref_id": ref_id,
                    "current": 0,
                    "recommended": 0,
                    "action": "删除",
                    "priority": "中"
                }
            else:
                rec = {
                    "ref_id": ref_id,
                    "current": stat.count,
                    "recommended": stat.count,
                    "action": "保留",
                    "priority": "低"
                }
            recommendations.append(rec)
        
        # 按优先级排序
        priority_order = {"高": 0, "中": 1, "低": 2}
        recommendations.sort(key=lambda x: priority_order[x["priority"]])
        
        return recommendations
    
    def generate_report(self, max_citations: int = 2) -> str:
        """
        生成分析报告
        
        Args:
            max_citations: 每篇文献最大引用次数
            
        Returns:
            Markdown格式的报告
        """
        if not self.citations:
            self.analyze()
        
        recommendations = self.generate_recommendations(max_citations)
        
        report = []
        report.append("# 引用分析报告\n")
        report.append(f"**分析文件**: {self.file_path or '文本输入'}\n")
        report.append(f"**总引用数**: {sum(s.count for s in self.citations.values())}\n")
        report.append(f"**文献数量**: {len(self.citations)}\n\n")
        
        report.append("## 引用分布统计\n\n")
        report.append("| 文献编号 | 引用次数 | 建议操作 | 优先级 |\n")
        report.append("|----------|----------|----------|--------|\n")
        
        for rec in recommendations:
            action_str = f"{rec['action']} ({rec['current']}→{rec['recommended']})"
            report.append(f"| [{rec['ref_id']}] | {rec['current']}次 | {action_str} | {rec['priority']} |\n")
        
        report.append("\n## 优化建议\n\n")
        report.append(f"根据学术规范，建议每篇文献引用不超过{max_citations}次。\n\n")
        
        high_priority = [r for r in recommendations if r["priority"] == "高"]
        if high_priority:
            report.append("### 需要优先处理\n\n")
            for rec in high_priority:
                report.append(f"- **[{rec['ref_id']}]**: 当前引用{rec['current']}次，建议精简为{rec['recommended']}次\n")
        
        return "".join(report)


# CLI接口
if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="论文引用分析器")
    parser.add_argument("--paper", "-p", required=True, help="论文文件路径")
    parser.add_argument("--max", "-m", type=int, default=2, help="每篇文献最大引用次数")
    parser.add_argument("--output", "-o", help="输出报告路径")
    
    args = parser.parse_args()
    
    analyzer = CitationAnalyzer(file_path=args.paper)
    report = analyzer.generate_report(max_citations=args.max)
    
    if args.output:
        with open(args.output, 'w', encoding='utf-8') as f:
            f.write(report)
        print(f"报告已保存至: {args.output}")
    else:
        print(report)
