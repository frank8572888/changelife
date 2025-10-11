#!/usr/bin/env python3
"""
增强版演示 - 展示深度内容提取功能
"""

from iterative_agent import IterativeAgent, Solution, ValidationResult, IterationResult
from rich.console import Console
from rich.panel import Panel
from rich.progress import Progress, SpinnerColumn, TextColumn
from datetime import datetime
import json

console = Console()

def enhanced_demo():
    """增强版演示，展示真正的内容提取功能"""
    console.print(Panel(
        "[bold blue]🚀 增强版迭代式智能体演示[/bold blue]\n"
        "展示深度内容提取和解决方案分析功能",
        title="增强版演示"
    ))
    
    problem = "如何使用Python实现一个简单的Web爬虫来抓取网页数据？"
    console.print(f"[bold green]问题: {problem}[/bold green]")
    
    # 创建智能体
    agent = IterativeAgent()
    
    # 创建包含真实技术资源的解决方案
    solutions = [
        Solution(
            title="Python Web爬虫基础教程",
            description="使用requests和BeautifulSoup实现网页数据抓取的完整教程",
            methods=[
                "安装必要的库：pip install requests beautifulsoup4",
                "发送HTTP请求获取网页内容",
                "使用BeautifulSoup解析HTML结构",
                "提取目标数据并保存"
            ],
            links=[
                "https://realpython.com/python-web-scraping-practical-introduction/",
                "https://docs.python-requests.org/en/latest/user/quickstart/",
                "https://www.crummy.com/software/BeautifulSoup/bs4/doc/"
            ],
            confidence=0.9,
            timestamp=datetime.now().isoformat()
        )
    ]
    
    console.print("\n[bold yellow]🔍 深度分析资源链接并提取解决方案...[/bold yellow]")
    
    with Progress(
        SpinnerColumn(),
        TextColumn("[progress.description]{task.description}"),
        console=console,
    ) as progress:
        task = progress.add_task("分析资源内容...", total=None)
        
        # 验证解决方案并提取内容
        validations = agent.validator.validate_solutions(solutions, problem)
        
        progress.update(task, completed=True)
    
    # 显示详细结果
    console.print("\n[bold]📊 资源分析结果:[/bold]")
    
    for i, validation in enumerate(validations, 1):
        status = "✅" if validation.is_accessible else "❌"
        relevance = "高度相关" if validation.score > 0.7 else "相关" if validation.score > 0.3 else "不相关"
        
        console.print(f"\n[bold cyan]资源 {i}:[/bold cyan] {validation.link}")
        console.print(f"  状态: {status}")
        console.print(f"  相关性: {relevance} (评分: {validation.score:.2f})")
        
        if validation.extracted_solution and len(validation.extracted_solution) > 50:
            console.print(f"  [bold green]提取的解决方案:[/bold green]")
            # 显示前300字符
            solution_preview = validation.extracted_solution[:300] + "..." if len(validation.extracted_solution) > 300 else validation.extracted_solution
            console.print(Panel(solution_preview, border_style="green"))
    
    # 创建完整的迭代结果
    result = IterationResult(
        iteration=1,
        problem=problem,
        analysis="深度技术分析：Web爬虫涉及HTTP请求处理、HTML解析、数据提取等核心技术...",
        solutions=solutions,
        validations=validations,
        is_satisfactory=True,
        improvement_suggestions=[]
    )
    
    # 保存知识
    agent.knowledge_manager.save_iteration_result(result)
    
    # 生成增强版文档
    console.print("\n[bold blue]📝 生成增强版知识文档...[/bold blue]")
    doc_path = agent.document_generator.generate_knowledge_document(problem, [result])
    
    console.print(Panel(
        f"[bold green]🎉 增强版演示完成！[/bold green]\n\n"
        f"[bold blue]核心改进:[/bold blue]\n"
        f"✅ 深度内容提取 - 从链接中提取具体解决方案\n"
        f"✅ 智能相关性分析 - 基于解决方案质量评分\n"
        f"✅ 结构化知识整理 - 详细的解决步骤和代码示例\n"
        f"✅ 增强版文档生成 - 包含提取的解决方案内容\n\n"
        f"[bold yellow]生成的文档:[/bold yellow] {doc_path}\n"
        f"[bold yellow]资源分析数量:[/bold yellow] {len(validations)} 个链接\n"
        f"[bold yellow]有效解决方案:[/bold yellow] {sum(1 for v in validations if v.score > 0.3)} 个",
        title="🚀 演示结果"
    ))
    
    return doc_path, validations

def show_extracted_solutions(validations):
    """显示提取的解决方案详情"""
    console.print("\n[bold blue]📋 提取的解决方案详情:[/bold blue]")
    
    for i, validation in enumerate(validations, 1):
        if validation.is_accessible and validation.extracted_solution:
            console.print(f"\n[bold cyan]═══ 资源 {i} ═══[/bold cyan]")
            console.print(f"[bold]链接:[/bold] {validation.link}")
            console.print(f"[bold]评分:[/bold] {validation.score:.2f}")
            console.print(f"[bold]解决方案:[/bold]")
            console.print(Panel(validation.extracted_solution, border_style="blue"))

if __name__ == "__main__":
    try:
        doc_path, validations = enhanced_demo()
        
        # 询问是否显示详细的提取内容
        show_details = console.input("\n[bold cyan]是否显示提取的解决方案详情？(y/n): [/bold cyan]")
        if show_details.lower() in ['y', 'yes', '是']:
            show_extracted_solutions(validations)
        
        console.print(f"\n[bold green]✨ 查看完整文档: {doc_path}[/bold green]")
        
    except KeyboardInterrupt:
        console.print("\n[bold yellow]演示被用户中断[/bold yellow]")
    except Exception as e:
        console.print(f"[bold red]演示出错: {e}[/bold red]")
        import traceback
        traceback.print_exc()