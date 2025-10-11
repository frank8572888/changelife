#!/usr/bin/env python3
"""
测试迭代式智能体
"""

from iterative_agent import IterativeAgent
from rich.console import Console

console = Console()

def test_agent():
    """测试智能体功能"""
    try:
        console.print("[bold blue]初始化迭代式智能体...[/bold blue]")
        agent = IterativeAgent()
        
        # 测试问题
        test_problem = "如何使用Python实现一个简单的Web爬虫来抓取网页数据？"
        
        console.print(f"[bold green]测试问题: {test_problem}[/bold green]")
        
        # 解决问题
        doc_path = agent.solve_problem(test_problem)
        
        console.print(f"[bold cyan]生成的文档路径: {doc_path}[/bold cyan]")
        
        return True
        
    except Exception as e:
        console.print(f"[bold red]测试失败: {e}[/bold red]")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = test_agent()
    if success:
        console.print("[bold green]✅ 测试成功！[/bold green]")
    else:
        console.print("[bold red]❌ 测试失败！[/bold red]")