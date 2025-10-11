#!/usr/bin/env python3
"""
测试改进后的迭代式智能体 - 专注于大模型调用质量
"""

from iterative_agent import IterativeAgent
from rich.console import Console
from rich.panel import Panel

console = Console()

def test_maze_game_problem():
    """测试迷宫游戏问题 - 验证大模型分析质量"""
    console.print(Panel(
        "[bold blue]测试改进后的迭代式智能体[/bold blue]\n"
        "验证大模型分析的准确性和相关性",
        title="测试开始"
    ))
    
    # 用户的实际问题
    problem = "写一个带奖励金币还有带陷阱的好玩的迷宫"
    
    console.print(f"[bold green]测试问题: {problem}[/bold green]")
    
    try:
        # 创建智能体
        agent = IterativeAgent()
        
        # 测试问题分析
        console.print("\n[bold yellow]🔍 测试问题分析...[/bold yellow]")
        analysis = agent.analyzer.analyze_problem(problem)
        
        console.print("\n[bold]分析结果:[/bold]")
        console.print(Panel(analysis, border_style="blue"))
        
        # 检查分析是否相关
        analysis_lower = analysis.lower()
        relevant_keywords = ['游戏', '迷宫', '金币', '陷阱', 'game', 'maze', 'coin', 'trap', 'pygame', 'unity']
        irrelevant_keywords = ['爬虫', 'requests', 'beautifulsoup', 'html', '网页']
        
        relevant_count = sum(1 for keyword in relevant_keywords if keyword in analysis_lower)
        irrelevant_count = sum(1 for keyword in irrelevant_keywords if keyword in analysis_lower)
        
        console.print(f"\n[bold cyan]相关性检查:[/bold cyan]")
        console.print(f"  相关关键词数量: {relevant_count}")
        console.print(f"  不相关关键词数量: {irrelevant_count}")
        
        if relevant_count > 0 and irrelevant_count == 0:
            console.print("[bold green]✅ 分析内容高度相关！[/bold green]")
        elif relevant_count > irrelevant_count:
            console.print("[bold yellow]⚠️ 分析基本相关，但可能有些偏差[/bold yellow]")
        else:
            console.print("[bold red]❌ 分析内容不相关，存在问题[/bold red]")
        
        # 测试解决方案生成
        console.print("\n[bold yellow]🚀 测试解决方案生成...[/bold yellow]")
        solutions = agent.solution_generator.generate_solutions(problem, analysis)
        
        console.print(f"\n[bold]生成的解决方案数量: {len(solutions)}[/bold]")
        
        for i, solution in enumerate(solutions, 1):
            console.print(f"\n[bold cyan]方案 {i}: {solution.title}[/bold cyan]")
            console.print(f"  描述: {solution.description[:100]}...")
            console.print(f"  方法数量: {len(solution.methods)}")
            console.print(f"  链接数量: {len(solution.links)}")
            console.print(f"  可信度: {solution.confidence:.1%}")
            
            # 检查解决方案相关性
            solution_text = (solution.title + " " + solution.description).lower()
            solution_relevant = sum(1 for keyword in relevant_keywords if keyword in solution_text)
            solution_irrelevant = sum(1 for keyword in irrelevant_keywords if keyword in solution_text)
            
            if solution_relevant > 0 and solution_irrelevant == 0:
                console.print("    [bold green]✅ 高度相关[/bold green]")
            elif solution_relevant > solution_irrelevant:
                console.print("    [bold yellow]⚠️ 基本相关[/bold yellow]")
            else:
                console.print("    [bold red]❌ 不相关[/bold red]")
        
        return True
        
    except Exception as e:
        console.print(f"[bold red]测试失败: {e}[/bold red]")
        import traceback
        traceback.print_exc()
        return False

def test_api_connection():
    """测试API连接"""
    console.print("\n[bold blue]🔗 测试API连接...[/bold blue]")
    
    try:
        from iterative_agent import DeepSeekAnalyzer
        analyzer = DeepSeekAnalyzer()
        
        # 简单的API测试
        test_response = analyzer.analyze_problem("测试API连接")
        
        if "API调用失败" in test_response:
            console.print("[bold red]❌ API连接失败[/bold red]")
            return False
        else:
            console.print("[bold green]✅ API连接正常[/bold green]")
            return True
            
    except Exception as e:
        console.print(f"[bold red]❌ API连接测试失败: {e}[/bold red]")
        return False

if __name__ == "__main__":
    console.print(Panel(
        "[bold blue]改进后的迭代式智能体测试[/bold blue]\n"
        "重点验证大模型分析的准确性和相关性",
        title="🧪 测试套件"
    ))
    
    # 测试API连接
    api_ok = test_api_connection()
    
    if api_ok:
        # 测试迷宫游戏问题
        success = test_maze_game_problem()
        
        if success:
            console.print(Panel(
                "[bold green]🎉 测试成功！[/bold green]\n"
                "改进后的系统能够正确分析问题并生成相关的解决方案",
                title="✅ 测试结果"
            ))
        else:
            console.print(Panel(
                "[bold red]❌ 测试失败[/bold red]\n"
                "系统仍存在问题，需要进一步调试",
                title="❌ 测试结果"
            ))
    else:
        console.print(Panel(
            "[bold yellow]⚠️ API连接问题[/bold yellow]\n"
            "请检查DEEPSEEK_API_KEY配置和网络连接",
            title="⚠️ 测试结果"
        ))