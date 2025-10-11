#!/usr/bin/env python3
"""
迭代式智能体演示版本 - 避免长时间API调用
"""

from iterative_agent import IterativeAgent, Solution, ValidationResult, IterationResult
from rich.console import Console
from rich.panel import Panel
from datetime import datetime
import json

console = Console()

def demo_agent():
    """演示智能体功能"""
    console.print(Panel(
        "[bold blue]迭代式智能体演示[/bold blue]\n"
        "展示完整的问题解决流程",
        title="演示"
    ))
    
    # 模拟一个完整的解决过程
    problem = "如何使用Python实现一个简单的Web爬虫来抓取网页数据？"
    
    console.print(f"[bold green]问题: {problem}[/bold green]")
    
    # 创建模拟的解决方案
    solutions = [
        Solution(
            title="Python Web爬虫基础方案",
            description="使用requests和BeautifulSoup实现简单的网页数据抓取",
            methods=[
                "安装必要的库：pip install requests beautifulsoup4",
                "编写基础爬虫代码发送HTTP请求",
                "使用BeautifulSoup解析HTML内容",
                "提取所需数据并保存到文件"
            ],
            links=[
                "https://docs.python-requests.org/",
                "https://www.crummy.com/software/BeautifulSoup/bs4/doc/",
                "https://realpython.com/python-web-scraping-practical-introduction/"
            ],
            confidence=0.9,
            timestamp=datetime.now().isoformat()
        ),
        Solution(
            title="进阶爬虫方案",
            description="使用Scrapy框架实现更复杂的爬虫系统",
            methods=[
                "安装Scrapy框架：pip install scrapy",
                "创建Scrapy项目和Spider",
                "配置数据管道和中间件",
                "处理反爬虫机制"
            ],
            links=[
                "https://scrapy.org/",
                "https://docs.scrapy.org/en/latest/",
                "https://github.com/scrapy/scrapy"
            ],
            confidence=0.85,
            timestamp=datetime.now().isoformat()
        )
    ]
    
    # 验证链接
    console.print("\n[bold yellow]验证解决方案链接...[/bold yellow]")
    
    agent = IterativeAgent()
    validations = agent.validator.validate_solutions(solutions, problem)
    
    # 显示验证结果
    console.print("\n[bold]验证结果:[/bold]")
    for validation in validations:
        status = "✅" if validation.is_accessible else "❌"
        relevance = "相关" if validation.is_relevant else "不相关"
        console.print(f"  {status} {validation.link} - {relevance} (评分: {validation.score:.2f})")
    
    # 创建迭代结果
    result = IterationResult(
        iteration=1,
        problem=problem,
        analysis="技术分析：Web爬虫需要处理HTTP请求、HTML解析、数据提取等核心技术难点...",
        solutions=solutions,
        validations=validations,
        is_satisfactory=True,
        improvement_suggestions=[]
    )
    
    # 保存知识
    agent.knowledge_manager.save_iteration_result(result)
    
    # 生成文档
    console.print("\n[bold blue]生成知识文档...[/bold blue]")
    doc_path = agent.document_generator.generate_knowledge_document(problem, [result])
    
    console.print(Panel(
        f"[bold green]演示完成！[/bold green]\n"
        f"解决方案数量: {len(solutions)}\n"
        f"链接验证: {sum(1 for v in validations if v.is_accessible)}/{len(validations)} 可访问\n"
        f"知识文档: {doc_path}",
        title="结果"
    ))
    
    return doc_path

if __name__ == "__main__":
    doc_path = demo_agent()
    
    # 显示生成的文档内容
    console.print(f"\n[bold cyan]查看生成的文档内容:[/bold cyan]")
    try:
        with open(doc_path, 'r', encoding='utf-8') as f:
            content = f.read()
        console.print(Panel(content[:1000] + "..." if len(content) > 1000 else content, title="文档内容"))
    except Exception as e:
        console.print(f"[bold red]读取文档失败: {e}[/bold red]")