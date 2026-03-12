#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
报告生成器模块

生成引用分析的详细报告和修改说明文档。
"""

from typing import List, Dict, Any
from datetime import datetime
from pathlib import Path


class ReportGenerator:
    """
    报告生成器
    
    生成各种格式的分析报告，包括Markdown、HTML等。
    """
    
    def __init__(self, title: str = "论文引用分析报告"):
        """
        初始化生成器
        
        Args:
            title: 报告标题
        """
        self.title = title
        self.sections = []
    
    def add_section(self, title: str, content: str):
        """
        添加章节
        
        Args:
            title: 章节标题
            content: 章节内容（Markdown格式）
        """
        self.sections.append({"title": title, "content": content})
    
    def generate_markdown(self, citation_stats: Dict, 
                         recommendations: List[Dict]) -> str:
        """
        生成Markdown格式报告
        
        Args:
            citation_stats: 引用统计数据
            recommendations: 优化建议列表
            
        Returns:
            Markdown文本
        """
        lines = []
        
        # 标题
        lines.append(f"# {self.title}\n")
        lines.append(f"**生成时间**: {datetime.now().strftime('%Y-%m-%d %H:%M')}\n\n")
        
        # 摘要
        total_refs = len(citation_stats)
        total_citations = sum(s.count for s in citation_stats.values())
        redundant = sum(1 for r in recommendations if r["priority"] == "高")
        
        lines.append("## 摘要\n\n")
        lines.append(f"- **文献总数**: {total_refs}篇\n")
        lines.append(f"- **引用总数**: {total_citations}次\n")
        lines.append(f"- **需精简文献**: {redundant}篇\n\n")
        
        # 引用分布表
        lines.append("## 引用分布统计\n\n")
        lines.append("| 文献编号 | 引用次数 | 建议操作 | 优先级 |\n")
        lines.append("|----------|----------|----------|--------|\n")
        
        for rec in recommendations:
            action = f"{rec['action']} ({rec['current']}→{rec['recommended']})"
            lines.append(f"| [{rec['ref_id']}] | {rec['current']}次 | {action} | {rec['priority']} |\n")
        
        # 详细建议
        lines.append("\n## 详细修改建议\n\n")
        
        high_priority = [r for r in recommendations if r["priority"] == "高"]
        if high_priority:
            lines.append("### 🔴 高优先级（需立即处理）\n\n")
            for rec in high_priority:
                lines.append(f"**[{rec['ref_id']}]**\n")
                lines.append(f"- 当前引用: {rec['current']}次\n")
                lines.append(f"- 建议改为: {rec['recommended']}次\n")
                lines.append(f"- 操作: {rec['action']}\n\n")
        
        medium_priority = [r for r in recommendations if r["priority"] == "中"]
        if medium_priority:
            lines.append("### 🟡 中优先级（建议处理）\n\n")
            for rec in medium_priority:
                lines.append(f"- **[{rec['ref_id']}]**: {rec['action']}\n")
            lines.append("\n")
        
        # 优化策略说明
        lines.append("## 优化原则\n\n")
        lines.append("1. **核心概念引用**: 理论支撑处必须保留\n")
        lines.append("2. **方法学引用**: 研究方法相关引用优先保留\n")
        lines.append("3. **删除重复**: 同一章节内连续重复引用可删除\n")
        lines.append("4. **结论精简**: 结论段落建议减少具体引用\n\n")
        
        return "".join(lines)
    
    def generate_html(self, citation_stats: Dict, 
                     recommendations: List[Dict]) -> str:
        """
        生成HTML格式报告
        
        Args:
            citation_stats: 引用统计数据
            recommendations: 优化建议列表
            
        Returns:
            HTML文本
        """
        md_content = self.generate_markdown(citation_stats, recommendations)
        
        # 简单的Markdown转HTML
        html = f"""<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>{self.title}</title>
    <style>
        body {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; max-width: 900px; margin: 0 auto; padding: 20px; }}
        h1 {{ color: #333; border-bottom: 2px solid #4CAF50; padding-bottom: 10px; }}
        h2 {{ color: #555; margin-top: 30px; }}
        table {{ border-collapse: collapse; width: 100%; margin: 20px 0; }}
        th, td {{ border: 1px solid #ddd; padding: 12px; text-align: left; }}
        th {{ background-color: #4CAF50; color: white; }}
        tr:nth-child(even) {{ background-color: #f2f2f2; }}
        .priority-high {{ color: #f44336; font-weight: bold; }}
        .priority-medium {{ color: #ff9800; }}
        .priority-low {{ color: #4CAF50; }}
    </style>
</head>
<body>
{self._md_to_html(md_content)}
</body>
</html>"""
        return html
    
    def _md_to_html(self, md: str) -> str:
        """简单的Markdown转HTML"""
        html = md
        
        # 标题
        html = html.replace("# ", "<h1>").replace("\n## ", "</p><h2>")
        html = html.replace("\n### ", "</p><h3>")
        html = html.replace("\n\n", "</p><p>")
        
        # 表格（简化处理）
        lines = html.split("\n")
        result = []
        in_table = False
        
        for line in lines:
            if line.startswith("|"):
                if not in_table:
                    result.append("<table>")
                    in_table = True
                
                cells = [c.strip() for c in line.split("|")[1:-1]]
                if "---" in cells[0]:
                    continue  # 跳过分隔行
                    
                row = "<tr>" + "".join(f"<td>{c}</td>" for c in cells) + "</tr>"
                result.append(row)
            else:
                if in_table:
                    result.append("</table>")
                    in_table = False
                result.append(line)
        
        if in_table:
            result.append("</table>")
        
        return "\n".join(result)
    
    def save_report(self, content: str, output_path: str):
        """
        保存报告到文件
        
        Args:
            content: 报告内容
            output_path: 输出路径
        """
        Path(output_path).parent.mkdir(parents=True, exist_ok=True)
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"报告已保存: {output_path}")


# 快速生成函数
def quick_report(citation_stats: Dict, output_path: str = None) -> str:
    """
    快速生成报告
    
    Args:
        citation_stats: 引用统计
        output_path: 输出路径（None则返回文本）
        
    Returns:
        报告内容
    """
    # 生成建议
    recommendations = []
    for ref_id, stat in citation_stats.items():
        if stat.count > 2:
            recommendations.append({
                "ref_id": ref_id,
                "current": stat.count,
                "recommended": 2,
                "action": "精简",
                "priority": "高" if stat.count > 5 else "中"
            })
        else:
            recommendations.append({
                "ref_id": ref_id,
                "current": stat.count,
                "recommended": stat.count,
                "action": "保留",
                "priority": "低"
            })
    
    generator = ReportGenerator()
    report = generator.generate_markdown(citation_stats, recommendations)
    
    if output_path:
        generator.save_report(report, output_path)
    
    return report


if __name__ == "__main__":
    # 示例用法
    print("报告生成器 - 示例")
    print("=" * 50)
    
    from citation_analyzer import CitationStat
    
    # 示例数据
    stats = {
        "1": CitationStat("1", "李晓黎", "文化景观理论", 3, []),
        "2": CitationStat("2", "蒋姣龙", "乡村有机更新", 7, []),
        "3": CitationStat("3", "张京祥", "乡村复兴", 2, []),
    }
    
    recommendations = [
        {"ref_id": "2", "current": 7, "recommended": 2, "action": "精简", "priority": "高"},
        {"ref_id": "1", "current": 3, "recommended": 1, "action": "精简", "priority": "中"},
        {"ref_id": "3", "current": 2, "recommended": 1, "action": "精简", "priority": "低"},
    ]
    
    generator = ReportGenerator("示例报告")
    report = generator.generate_markdown(stats, recommendations)
    print(report)
