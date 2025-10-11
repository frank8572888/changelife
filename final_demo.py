#!/usr/bin/env python3
"""
迭代式智能体最终演示
展示完整的问题解决流程
"""

from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.markdown import Markdown
import os

console = Console()

def show_system_overview():
    """显示系统概览"""
    console.print(Panel(
        "[bold blue]🤖 迭代式智能体系统[/bold blue]\n\n"
        "一个能够自动完成从问题分析到知识文档生成的完整流程的AI系统\n\n"
        "[bold green]✅ 核心功能:[/bold green]\n"
        "• 用户输入问题 - 支持自然语言描述技术需求\n"
        "• AI深度分析 - 使用DeepSeek API分析技术难点\n"
        "• 自动生成解决方案 - 提供具体方法和资源链接\n"
        "• 验证解决方案有效性 - 检查链接可访问性和内容相关性\n"
        "• 迭代优化机制 - 自动改进不完善的解决方案\n"
        "• 知识管理 - 汇总所有解决问题的知识\n"
        "• 生成结构化文档 - 输出完整的解决方案文档",
        title="系统介绍"
    ))

def show_architecture():
    """显示系统架构"""
    table = Table(title="🏗️ 系统架构组件")
    table.add_column("组件", style="cyan", no_wrap=True)
    table.add_column("功能", style="magenta")
    table.add_column("技术", style="green")
    
    table.add_row("IterativeAgent", "核心引擎，协调整个流程", "Python主类")
    table.add_row("DeepSeekAnalyzer", "深度分析技术难点", "DeepSeek API")
    table.add_row("SolutionGenerator", "生成解决方案", "AI + 模板")
    table.add_row("SolutionValidator", "验证链接和内容", "HTTP + BeautifulSoup")
    table.add_row("IterativeOptimizer", "迭代优化机制", "评估算法")
    table.add_row("KnowledgeManager", "知识存储管理", "JSON文件")
    table.add_row("DocumentGenerator", "文档生成", "Markdown")
    
    console.print(table)

def show_workflow():
    """显示工作流程"""
    workflow = """
## 🔄 工作流程

1. **问题输入** → 用户输入自然语言问题
2. **深度分析** → DeepSeek API分析技术难点和挑战
3. **方案生成** → 自动生成多个解决方案和资源链接
4. **方案验证** → 验证链接可访问性和内容相关性
5. **结果评估** → 评估当前迭代结果的满意度
6. **迭代优化** → 如不满意，自动改进并重复流程
7. **知识存储** → 保存所有迭代结果到知识库
8. **文档生成** → 输出结构化的Markdown解决方案文档
"""
    console.print(Markdown(workflow))

def show_example_output():
    """显示示例输出"""
    console.print(Panel(
        "[bold yellow]📝 示例输出文档结构:[/bold yellow]\n\n"
        "# 问题解决方案文档\n"
        "## 问题描述\n"
        "[用户输入的问题]\n\n"
        "## 技术分析\n"
        "[DeepSeek AI生成的深度技术分析]\n\n"
        "## 解决方案\n"
        "### 方案 1: [解决方案标题]\n"
        "**描述**: [详细描述]\n"
        "**实现方法**: [具体步骤]\n"
        "**参考资源**: [相关链接]\n"
        "**可信度**: [评分]\n\n"
        "## 资源验证结果\n"
        "[链接可访问性和相关性验证表格]\n\n"
        "## 迭代历史\n"
        "[多次迭代的历史记录]",
        title="输出示例"
    ))

def show_usage_methods():
    """显示使用方法"""
    usage = """
## 🎯 使用方法

### 方式1：交互式运行
```bash
python iterative_agent.py
```

### 方式2：演示模式
```bash
python demo.py
```

### 方式3：编程调用
```python
from iterative_agent import IterativeAgent

agent = IterativeAgent()
doc_path = agent.solve_problem("您的问题")
print(f"解决方案文档: {doc_path}")
```
"""
    console.print(Markdown(usage))

def show_generated_files():
    """显示已生成的文件"""
    console.print("\n[bold cyan]📁 已生成的文件:[/bold cyan]")
    
    # 检查知识库文件
    knowledge_files = []
    if os.path.exists("knowledge_base"):
        knowledge_files = [f for f in os.listdir("knowledge_base") if f.endswith('.json')]
    
    # 检查输出文件
    output_files = []
    if os.path.exists("outputs"):
        output_files = [f for f in os.listdir("outputs") if f.endswith('.md')]
    
    table = Table()
    table.add_column("类型", style="cyan")
    table.add_column("文件", style="green")
    table.add_column("描述", style="yellow")
    
    for file in knowledge_files:
        table.add_row("知识库", f"knowledge_base/{file}", "迭代结果JSON数据")
    
    for file in output_files:
        table.add_row("输出文档", f"outputs/{file}", "Markdown解决方案文档")
    
    if not knowledge_files and not output_files:
        table.add_row("提示", "暂无文件", "运行demo.py或test_agent.py生成示例文件")
    
    console.print(table)

def main():
    """主演示函数"""
    console.clear()
    
    # 显示各个部分
    show_system_overview()
    console.print("\n")
    
    show_architecture()
    console.print("\n")
    
    show_workflow()
    console.print("\n")
    
    show_example_output()
    console.print("\n")
    
    show_usage_methods()
    console.print("\n")
    
    show_generated_files()
    
    # 最终总结
    console.print(Panel(
        "[bold green]🎉 迭代式智能体开发完成！[/bold green]\n\n"
        "[bold blue]主要成就:[/bold blue]\n"
        "✅ 完整实现了从问题输入到文档生成的全流程\n"
        "✅ 集成DeepSeek API进行深度技术分析\n"
        "✅ 实现了智能迭代优化机制\n"
        "✅ 支持链接验证和内容相关性分析\n"
        "✅ 提供了完整的知识管理和文档生成功能\n"
        "✅ 包含丰富的错误处理和恢复机制\n\n"
        "[bold yellow]立即开始使用:[/bold yellow]\n"
        "python iterative_agent.py  # 交互式使用\n"
        "python demo.py            # 快速演示",
        title="🚀 项目完成"
    ))

if __name__ == "__main__":
    main()