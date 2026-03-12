#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
PDF高亮标注模块

用于在参考文献PDF中高亮标注被引用的核心内容。
"""

import os
import fitz  # PyMuPDF
from typing import List, Tuple, Dict, Optional
from pathlib import Path


class PDFHighlighter:
    """
    PDF高亮标注器
    
    在PDF文件中搜索关键词并添加高亮标注。
    
    Attributes:
        input_dir (str): 输入PDF目录
        output_dir (str): 输出目录
        highlight_color (tuple): RGB高亮颜色
    """
    
    # 默认高亮颜色（黄色）
    DEFAULT_COLOR = (1, 1, 0)
    
    def __init__(self, input_dir: str, output_dir: str = None, 
                 highlight_color: Tuple[float, float, float] = None):
        """
        初始化高亮器
        
        Args:
            input_dir: 输入PDF文件目录
            output_dir: 输出目录（默认：input_dir/highlighted/）
            highlight_color: RGB颜色元组，默认黄色(1,1,0)
        """
        self.input_dir = Path(input_dir)
        self.output_dir = Path(output_dir) if output_dir else self.input_dir / "highlighted"
        self.highlight_color = highlight_color or self.DEFAULT_COLOR
        
        # 确保输出目录存在
        self.output_dir.mkdir(parents=True, exist_ok=True)
    
    def highlight_file(self, pdf_path: str, keywords: List[str], 
                       output_name: str = None) -> Dict:
        """
        高亮单个PDF文件
        
        Args:
            pdf_path: PDF文件路径
            keywords: 需要高亮的关键词列表
            output_name: 输出文件名（默认：原文件名加前缀）
            
        Returns:
            处理结果字典
        """
        pdf_path = Path(pdf_path)
        
        if not pdf_path.exists():
            return {"success": False, "error": f"文件不存在: {pdf_path}"}
        
        # 打开PDF
        try:
            doc = fitz.open(str(pdf_path))
        except Exception as e:
            return {"success": False, "error": f"无法打开PDF: {e}"}
        
        highlight_count = 0
        found_keywords = []
        
        # 遍历每一页
        for page_num in range(len(doc)):
            page = doc[page_num]
            
            # 搜索每个关键词
            for keyword in keywords:
                if not keyword or len(keyword.strip()) < 2:
                    continue
                
                # 尝试不同长度的关键词（中文PDF可能有编码问题）
                search_terms = [
                    keyword[:30],
                    keyword[:20] if len(keyword) > 20 else keyword,
                    keyword[:15] if len(keyword) > 15 else keyword,
                    keyword[:10] if len(keyword) > 10 else keyword
                ]
                
                for term in search_terms:
                    if not term.strip():
                        continue
                    
                    # 搜索文本
                    text_instances = page.search_for(term)
                    
                    if text_instances:
                        # 添加高亮
                        for inst in text_instances:
                            highlight = page.add_highlight_annot(inst)
                            highlight.set_colors(stroke=self.highlight_color)
                            highlight.update()
                        
                        highlight_count += len(text_instances)
                        if keyword not in found_keywords:
                            found_keywords.append(keyword)
                        break  # 找到后不再尝试更短的term
        
        # 保存文件
        if output_name:
            output_path = self.output_dir / output_name
        else:
            output_path = self.output_dir / f"[高亮]{pdf_path.name}"
        
        try:
            doc.save(str(output_path), garbage=4, deflate=True)
            doc.close()
        except Exception as e:
            return {"success": False, "error": f"保存失败: {e}"}
        
        return {
            "success": True,
            "input": str(pdf_path),
            "output": str(output_path),
            "highlights": highlight_count,
            "keywords_found": found_keywords,
            "pages": len(doc)
        }
    
    def highlight_batch(self, keywords_map: Dict[str, List[str]]) -> List[Dict]:
        """
        批量高亮多个PDF文件
        
        Args:
            keywords_map: {文件名: 关键词列表} 字典
            
        Returns:
            处理结果列表
        """
        results = []
        
        for filename, keywords in keywords_map.items():
            pdf_path = self.input_dir / filename
            
            if not pdf_path.exists():
                # 尝试模糊匹配
                matching_files = list(self.input_dir.glob(f"*{filename}*"))
                if matching_files:
                    pdf_path = matching_files[0]
                else:
                    results.append({
                        "success": False,
                        "file": filename,
                        "error": "文件未找到"
                    })
                    continue
            
            result = self.highlight_file(str(pdf_path), keywords)
            results.append(result)
        
        return results
    
    def highlight_all(self, keywords: List[str], pattern: str = "*.pdf") -> List[Dict]:
        """
        高亮目录下所有匹配的PDF文件
        
        Args:
            keywords: 关键词列表
            pattern: 文件匹配模式，默认*.pdf
            
        Returns:
            处理结果列表
        """
        pdf_files = list(self.input_dir.glob(pattern))
        results = []
        
        for pdf_file in pdf_files:
            if pdf_file.is_file() and pdf_file.suffix.lower() == '.pdf':
                result = self.highlight_file(str(pdf_file), keywords)
                results.append(result)
        
        return results
    
    @staticmethod
    def extract_text_from_pdf(pdf_path: str, page_num: int = None) -> str:
        """
        从PDF提取文本
        
        Args:
            pdf_path: PDF文件路径
            page_num: 页码（None表示全部）
            
        Returns:
            提取的文本
        """
        doc = fitz.open(pdf_path)
        
        if page_num is not None:
            if 0 <= page_num < len(doc):
                return doc[page_num].get_text()
            else:
                return ""
        else:
            text = ""
            for page in doc:
                text += page.get_text() + "\n"
            return text


# CLI接口
if __name__ == "__main__":
    import argparse
    import json
    
    parser = argparse.ArgumentParser(description="PDF高亮标注工具")
    parser.add_argument("--input", "-i", required=True, help="输入PDF文件或目录")
    parser.add_argument("--output", "-o", help="输出目录")
    parser.add_argument("--keywords", "-k", nargs="+", required=True, help="关键词列表")
    parser.add_argument("--color", "-c", choices=["yellow", "green", "blue", "red"],
                       default="yellow", help="高亮颜色")
    parser.add_argument("--json", "-j", action="store_true", help="输出JSON格式")
    
    args = parser.parse_args()
    
    # 颜色映射
    color_map = {
        "yellow": (1, 1, 0),
        "green": (0, 1, 0),
        "blue": (0, 0.5, 1),
        "red": (1, 0, 0)
    }
    
    highlighter = PDFHighlighter(
        input_dir=args.input if os.path.isdir(args.input) else os.path.dirname(args.input),
        output_dir=args.output,
        highlight_color=color_map[args.color]
    )
    
    if os.path.isfile(args.input):
        result = highlighter.highlight_file(args.input, args.keywords)
        results = [result]
    else:
        results = highlighter.highlight_all(args.keywords)
    
    if args.json:
        print(json.dumps(results, ensure_ascii=False, indent=2))
    else:
        for r in results:
            if r["success"]:
                print(f"✓ {r['input']}: {r['highlights']}处高亮")
            else:
                print(f"✗ {r.get('file', '未知')}: {r.get('error', '错误')}")
