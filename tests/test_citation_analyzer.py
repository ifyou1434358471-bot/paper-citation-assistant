#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试模块 - CitationAnalyzer
"""

import unittest
import sys
sys.path.insert(0, '../src')

from citation_analyzer import CitationAnalyzer, CitationStat


class TestCitationAnalyzer(unittest.TestCase):
    """测试引用分析器"""
    
    def setUp(self):
        """测试前准备"""
        self.sample_text = """
        这是引言部分，引用了文献[1]和[2]。
        
        第一章
        根据研究[1][2][3]，我们发现...
        后续研究[2]也证实了这一点。
        
        第二章
        理论基础[1][2][3][4]。
        
        结论
        综上所述[2][3]。
        """
        self.analyzer = CitationAnalyzer(text=self.sample_text)
    
    def test_analyze(self):
        """测试分析功能"""
        stats = self.analyzer.analyze()
        
        # 验证引用数量
        self.assertEqual(len(stats), 4)
        
        # 验证各文献引用次数
        self.assertEqual(stats["1"].count, 3)
        self.assertEqual(stats["2"].count, 5)
        self.assertEqual(stats["3"].count, 3)
        self.assertEqual(stats["4"].count, 1)
    
    def test_generate_recommendations(self):
        """测试生成建议"""
        self.analyzer.analyze()
        recommendations = self.analyzer.generate_recommendations(max_citations=2)
        
        # 验证建议数量
        self.assertEqual(len(recommendations), 4)
        
        # 验证高优先级（引用>5次）
        high_priority = [r for r in recommendations if r["priority"] == "高"]
        self.assertEqual(len(high_priority), 1)  # [2]引用5次
        
        # 验证中优先级（引用3次）
        medium_priority = [r for r in recommendations if r["priority"] == "中"]
        self.assertEqual(len(medium_priority), 2)  # [1]和[3]
    
    def test_empty_text(self):
        """测试空文本"""
        analyzer = CitationAnalyzer(text="")
        with self.assertRaises(ValueError):
            analyzer.analyze()


class TestCitationStat(unittest.TestCase):
    """测试CitationStat数据类"""
    
    def test_creation(self):
        """测试创建"""
        stat = CitationStat(
            ref_id="1",
            author="Test Author",
            title="Test Title",
            count=3,
            positions=[("引言", 1), ("正文", 2)]
        )
        
        self.assertEqual(stat.ref_id, "1")
        self.assertEqual(stat.count, 3)
    
    def test_str(self):
        """测试字符串表示"""
        stat = CitationStat("1", "Author", "Title", 5, [])
        self.assertIn("1", str(stat))
        self.assertIn("5次", str(stat))


if __name__ == "__main__":
    unittest.main()
