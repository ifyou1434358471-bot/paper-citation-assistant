#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
使用示例 - 论文引用整理助手

本文件展示如何使用paper-citation-assistant进行引用分析和PDF高亮
"""

import sys
sys.path.insert(0, '../src')

from citation_analyzer import CitationAnalyzer, CitationStat
from pdf_highlighter import PDFHighlighter
from report_generator import ReportGenerator


def example1_basic_analysis():
    """示例1: 基础引用分析"""
    print("=" * 60)
    print("示例1: 基础引用分析")
    print("=" * 60)
    
    # 模拟论文文本
    paper_text = """
    乡村振兴战略实施以来，大都市城郊村成为城乡融合发展的核心节点[2]。
    
    1 引言
    本文采用文献研究法[2][5]，实地调研法等方法。城乡融合发展理论强调[2]。
    
    2 理论基础
    文化景观理论指导乡村风貌营造[1]。产业融合理论提供路径支撑[5]。
    
    3 案例分析
    七灶村规划体现了文化景观理论[1]。乡村复兴理论认为[3]。
    
    4 结论
    本文总结了规划经验[2][3]。
    """
    
    # 创建分析器
    analyzer = CitationAnalyzer(text=paper_text)
    
    # 分析引用
    stats = analyzer.analyze()
    
    # 打印结果
    print("\n引用统计:")
    for ref_id, stat in stats.items():
        print(f"  [{ref_id}] 引用次数: {stat.count}")
    
    # 生成建议
    recommendations = analyzer.generate_recommendations(max_citations=2)
    print("\n优化建议:")
    for rec in recommendations:
        print(f"  [{rec['ref_id']}] {rec['current']}次 → {rec['recommended']}次 ({rec['priority']})")


def example2_pdf_highlighting():
    """示例2: PDF高亮标注"""
    print("\n" + "=" * 60)
    print("示例2: PDF高亮标注")
    print("=" * 60)
    
    print("\n注意: 本示例需要实际的PDF文件")
    print("代码示例:")
    print("""
    # 创建高亮器
    highlighter = PDFHighlighter(
        input_dir="references/",
        output_dir="highlighted/",
        highlight_color=(1, 1, 0)  # 黄色
    )
    
    # 定义关键词
    keywords = ["文化景观", "乡村更新", "产业融合"]
    
    # 高亮所有PDF
    results = highlighter.highlight_all(keywords)
    
    # 检查结果
    for result in results:
        if result["success"]:
            print(f"✓ {result['input']}: {result['highlights']}处高亮")
        else:
            print(f"✗ {result['file']}: {result['error']}")
    """)


def example3_generate_report():
    """示例3: 生成分析报告"""
    print("\n" + "=" * 60)
    print("示例3: 生成分析报告")
    print("=" * 60)
    
    # 模拟统计数据
    stats = {
        "1": CitationStat("1", "李晓黎", "文化景观理论", 3, []),
        "2": CitationStat("2", "蒋姣龙", "乡村有机更新", 7, []),
        "3": CitationStat("3", "张京祥", "乡村复兴", 2, []),
        "4": CitationStat("4", "杜春兰", "产业融合", 3, []),
        "5": CitationStat("5", "曾晔", "产村融合", 3, []),
    }
    
    # 生成建议
    recommendations = [
        {"ref_id": "2", "current": 7, "recommended": 2, "action": "精简", "priority": "高"},
        {"ref_id": "1", "current": 3, "recommended": 1, "action": "精简", "priority": "中"},
        {"ref_id": "4", "current": 3, "recommended": 1, "action": "精简", "priority": "中"},
        {"ref_id": "5", "current": 3, "recommended": 1, "action": "精简", "priority": "中"},
        {"ref_id": "3", "current": 2, "recommended": 1, "action": "精简", "priority": "低"},
    ]
    
    # 生成报告
    generator = ReportGenerator("示例论文引用分析报告")
    report = generator.generate_markdown(stats, recommendations)
    
    # 保存报告
    # generator.save_report(report, "example_report.md")
    
    print("\n报告预览:")
    print("-" * 60)
    print(report[:500] + "...")
    print("-" * 60)


def example4_complete_workflow():
    """示例4: 完整工作流程"""
    print("\n" + "=" * 60)
    print("示例4: 完整工作流程")
    print("=" * 60)
    
    print("""
完整工作流程演示:

1. 准备阶段
   - 准备论文文件(.docx)
   - 准备参考文献PDF文件

2. 分析阶段
   ```python
   analyzer = CitationAnalyzer(file_path="论文.docx")
   stats = analyzer.analyze()
   recommendations = analyzer.generate_recommendations(max_citations=2)
   ```

3. 高亮阶段
   ```python
   # 根据建议确定关键词
   keywords_map = {
       "文献1.pdf": ["关键句1", "关键句2"],
       "文献2.pdf": ["关键句3"],
   }
   
   highlighter = PDFHighlighter("参考文献/", "高亮版/")
   highlighter.highlight_batch(keywords_map)
   ```

4. 报告阶段
   ```python
   generator = ReportGenerator()
   report = generator.generate_markdown(stats, recommendations)
   generator.save_report(report, "report.md")
   ```

5. 输出成果
   - 修改说明文档 (report.md)
   - 高亮版PDF文件 (highlighted/*.pdf)
    """)


if __name__ == "__main__":
    # 运行所有示例
    example1_basic_analysis()
    example2_pdf_highlighting()
    example3_generate_report()
    example4_complete_workflow()
    
    print("\n" + "=" * 60)
    print("所有示例运行完成!")
    print("=" * 60)
    print("\n提示: 实际使用时需要准备论文文件和PDF参考文献")
    print("更多详情请查看文档: docs/SKILL.md")
