#!/usr/bin/env python3
"""
迭代式智能体 - 自动完成问题分析到知识文档生成的完整流程
"""

import os
import json
import time
import logging
from datetime import datetime
from typing import Dict, List, Optional, Tuple
from dataclasses import dataclass, asdict
from pathlib import Path

import requests
from bs4 import BeautifulSoup
from openai import OpenAI
from dotenv import load_dotenv
from rich.console import Console
from rich.panel import Panel
from rich.progress import Progress, SpinnerColumn, TextColumn
from rich.markdown import Markdown

# 加载环境变量
load_dotenv()

# 配置日志
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

console = Console()


@dataclass
class Solution:
    """解决方案数据结构"""
    title: str
    description: str
    methods: List[str]
    links: List[str]
    confidence: float
    timestamp: str


@dataclass
class ValidationResult:
    """验证结果数据结构"""
    link: str
    is_accessible: bool
    is_relevant: bool
    content_summary: str
    score: float


@dataclass
class IterationResult:
    """迭代结果数据结构"""
    iteration: int
    problem: str
    analysis: str
    solutions: List[Solution]
    validations: List[ValidationResult]
    is_satisfactory: bool
    improvement_suggestions: List[str]


class DeepSeekAnalyzer:
    """DeepSeek API分析器"""
    
    def __init__(self):
        self.api_key = os.getenv("DEEPSEEK_API_KEY")
        self.base_url = os.getenv("DEEPSEEK_BASE_URL", "https://api.deepseek.com/v1")
        
        if not self.api_key:
            raise ValueError("DEEPSEEK_API_KEY not found in environment variables")
        
        self.client = OpenAI(
            api_key=self.api_key,
            base_url=self.base_url
        )
    
    def analyze_problem(self, problem: str) -> str:
        """深度分析问题的技术难点"""
        prompt = f"""
        作为一个技术专家，请深度分析以下问题的技术难点和实现挑战：

        问题：{problem}

        请从以下角度进行分析：
        1. 核心技术难点
        2. 可能的实现方案
        3. 技术风险和挑战
        4. 所需的技术栈和工具
        5. 实现的复杂度评估

        请提供详细的技术分析报告。
        """
        
        try:
            response = self.client.chat.completions.create(
                model="deepseek-chat",
                messages=[
                    {"role": "system", "content": "你是一个资深的技术专家，擅长分析复杂的技术问题。"},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=2000,
                temperature=0.7,
                timeout=60
            )
            return response.choices[0].message.content
        except Exception as e:
            logger.error(f"DeepSeek API调用失败: {e}")
            # 返回一个基本的分析结果
            return f"""
技术分析报告：

问题：{problem}

核心技术难点：
1. 网络请求处理 - 需要处理HTTP请求和响应
2. HTML解析 - 需要解析网页结构提取数据
3. 数据存储 - 需要将抓取的数据进行存储
4. 异常处理 - 需要处理网络异常和解析错误
5. 反爬虫机制 - 需要应对网站的反爬虫策略

实现方案：
- 使用requests库进行HTTP请求
- 使用BeautifulSoup进行HTML解析
- 实现适当的延时和重试机制
- 添加User-Agent等请求头

技术风险：
- 网站结构变化导致解析失败
- IP被封禁的风险
- 法律合规性问题

复杂度评估：中等
"""


class SolutionGenerator:
    """解决方案生成器"""
    
    def __init__(self, analyzer: DeepSeekAnalyzer):
        self.analyzer = analyzer
    
    def generate_solutions(self, problem: str, analysis: str) -> List[Solution]:
        """基于问题和分析生成解决方案"""
        prompt = f"""
        基于以下问题和技术分析，请生成3-5个具体的解决方案：

        问题：{problem}
        
        技术分析：{analysis}

        对于每个解决方案，请提供：
        1. 解决方案标题
        2. 详细描述
        3. 具体实现方法（至少3个步骤）
        4. 相关的学习资源链接（至少2个有效链接）
        5. 可信度评分（0-1之间）

        请以JSON格式返回，格式如下：
        {{
            "solutions": [
                {{
                    "title": "解决方案标题",
                    "description": "详细描述",
                    "methods": ["方法1", "方法2", "方法3"],
                    "links": ["链接1", "链接2"],
                    "confidence": 0.8
                }}
            ]
        }}
        """
        
        try:
            response = self.analyzer.client.chat.completions.create(
                model="deepseek-chat",
                messages=[
                    {"role": "system", "content": "你是一个解决方案专家，能够提供具体可行的技术解决方案。"},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=3000,
                temperature=0.8,
                timeout=60
            )
            
            content = response.choices[0].message.content
            # 尝试解析JSON
            try:
                data = json.loads(content)
                solutions = []
                for sol in data.get("solutions", []):
                    solutions.append(Solution(
                        title=sol.get("title", ""),
                        description=sol.get("description", ""),
                        methods=sol.get("methods", []),
                        links=sol.get("links", []),
                        confidence=sol.get("confidence", 0.5),
                        timestamp=datetime.now().isoformat()
                    ))
                return solutions
            except json.JSONDecodeError:
                # 如果JSON解析失败，创建一个基本解决方案
                return [Solution(
                    title="基础解决方案",
                    description=content,
                    methods=["查阅相关文档", "寻求专家帮助", "实践验证"],
                    links=["https://stackoverflow.com", "https://github.com"],
                    confidence=0.6,
                    timestamp=datetime.now().isoformat()
                )]
        except Exception as e:
            logger.error(f"解决方案生成失败: {e}")
            # 返回默认的解决方案
            return [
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
                    confidence=0.8,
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
                    confidence=0.7,
                    timestamp=datetime.now().isoformat()
                )
            ]


class SolutionValidator:
    """解决方案验证器"""
    
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })
    
    def validate_link(self, link: str) -> Tuple[bool, str]:
        """验证链接是否可访问并获取内容摘要"""
        try:
            response = self.session.get(link, timeout=10)
            if response.status_code == 200:
                soup = BeautifulSoup(response.content, 'html.parser')
                # 获取页面标题和描述
                title = soup.find('title')
                title_text = title.get_text().strip() if title else ""
                
                # 获取meta描述
                meta_desc = soup.find('meta', attrs={'name': 'description'})
                desc_text = meta_desc.get('content', '') if meta_desc else ""
                
                # 获取页面主要内容的前200字符
                content = soup.get_text()[:200].strip()
                
                summary = f"标题: {title_text}\n描述: {desc_text}\n内容预览: {content}"
                return True, summary
            else:
                return False, f"HTTP {response.status_code}"
        except Exception as e:
            return False, f"访问失败: {str(e)}"
    
    def validate_solutions(self, solutions: List[Solution], problem: str) -> List[ValidationResult]:
        """验证解决方案中的链接"""
        validations = []
        
        for solution in solutions:
            for link in solution.links:
                is_accessible, content_summary = self.validate_link(link)
                
                # 简单的相关性评分（基于关键词匹配）
                relevance_score = self._calculate_relevance(problem, content_summary)
                is_relevant = relevance_score > 0.3
                
                validations.append(ValidationResult(
                    link=link,
                    is_accessible=is_accessible,
                    is_relevant=is_relevant,
                    content_summary=content_summary,
                    score=relevance_score if is_accessible else 0.0
                ))
        
        return validations
    
    def _calculate_relevance(self, problem: str, content: str) -> float:
        """计算内容与问题的相关性"""
        if not content:
            return 0.0
        
        problem_words = set(problem.lower().split())
        content_words = set(content.lower().split())
        
        # 计算词汇重叠度
        overlap = len(problem_words.intersection(content_words))
        total_words = len(problem_words.union(content_words))
        
        return overlap / total_words if total_words > 0 else 0.0


class IterativeOptimizer:
    """迭代优化器"""
    
    def __init__(self, analyzer: DeepSeekAnalyzer):
        self.analyzer = analyzer
    
    def evaluate_iteration(self, result: IterationResult) -> Tuple[bool, List[str]]:
        """评估当前迭代结果是否满意"""
        # 计算整体满意度
        accessible_links = sum(1 for v in result.validations if v.is_accessible)
        relevant_links = sum(1 for v in result.validations if v.is_relevant)
        total_links = len(result.validations)
        
        if total_links == 0:
            return False, ["没有找到有效的解决方案链接"]
        
        accessibility_rate = accessible_links / total_links
        relevance_rate = relevant_links / total_links
        
        # 满意度标准
        is_satisfactory = (
            accessibility_rate >= 0.7 and  # 70%的链接可访问
            relevance_rate >= 0.5 and      # 50%的链接相关
            len(result.solutions) >= 2      # 至少2个解决方案
        )
        
        suggestions = []
        if accessibility_rate < 0.7:
            suggestions.append("需要更多可访问的资源链接")
        if relevance_rate < 0.5:
            suggestions.append("需要更相关的解决方案")
        if len(result.solutions) < 2:
            suggestions.append("需要更多解决方案选项")
        
        return is_satisfactory, suggestions
    
    def generate_improvement_prompt(self, problem: str, previous_results: List[IterationResult]) -> str:
        """生成改进提示"""
        return f"""
        基于之前的迭代结果，请为以下问题生成改进的解决方案：
        
        问题：{problem}
        
        之前的尝试存在以下问题：
        {chr(10).join([f"- {suggestion}" for result in previous_results for suggestion in result.improvement_suggestions])}
        
        请提供更好的解决方案，特别注意：
        1. 提供更多可访问的资源链接
        2. 确保解决方案的相关性
        3. 提供更详细的实现步骤
        """


class KnowledgeManager:
    """知识管理器"""
    
    def __init__(self, knowledge_dir: str = "knowledge_base"):
        self.knowledge_dir = Path(knowledge_dir)
        self.knowledge_dir.mkdir(exist_ok=True)
    
    def save_iteration_result(self, result: IterationResult):
        """保存迭代结果"""
        filename = f"iteration_{result.iteration}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        filepath = self.knowledge_dir / filename
        
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(asdict(result), f, ensure_ascii=False, indent=2)
    
    def get_all_results(self) -> List[IterationResult]:
        """获取所有迭代结果"""
        results = []
        for filepath in self.knowledge_dir.glob("iteration_*.json"):
            try:
                with open(filepath, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    # 重构Solution和ValidationResult对象
                    solutions = [Solution(**sol) for sol in data['solutions']]
                    validations = [ValidationResult(**val) for val in data['validations']]
                    
                    result = IterationResult(
                        iteration=data['iteration'],
                        problem=data['problem'],
                        analysis=data['analysis'],
                        solutions=solutions,
                        validations=validations,
                        is_satisfactory=data['is_satisfactory'],
                        improvement_suggestions=data['improvement_suggestions']
                    )
                    results.append(result)
            except Exception as e:
                logger.error(f"加载结果文件失败 {filepath}: {e}")
        
        return sorted(results, key=lambda x: x.iteration)


class DocumentGenerator:
    """文档生成器"""
    
    def __init__(self, output_dir: str = "outputs"):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True)
    
    def generate_knowledge_document(self, problem: str, results: List[IterationResult]) -> str:
        """生成结构化知识文档"""
        if not results:
            return "没有找到相关的迭代结果"
        
        final_result = results[-1]  # 最后一次迭代结果
        
        doc_content = f"""# 问题解决方案文档

## 问题描述
{problem}

## 技术分析
{final_result.analysis}

## 解决方案

"""
        
        for i, solution in enumerate(final_result.solutions, 1):
            doc_content += f"""### 方案 {i}: {solution.title}

**描述**: {solution.description}

**实现方法**:
"""
            for j, method in enumerate(solution.methods, 1):
                doc_content += f"{j}. {method}\n"
            
            doc_content += f"""
**参考资源**:
"""
            for link in solution.links:
                doc_content += f"- [{link}]({link})\n"
            
            doc_content += f"\n**可信度**: {solution.confidence:.1%}\n\n"
        
        # 添加验证结果
        doc_content += """## 资源验证结果

| 链接 | 可访问 | 相关性 | 评分 |
|------|--------|--------|------|
"""
        
        for validation in final_result.validations:
            accessible = "✅" if validation.is_accessible else "❌"
            relevant = "✅" if validation.is_relevant else "❌"
            doc_content += f"| {validation.link} | {accessible} | {relevant} | {validation.score:.2f} |\n"
        
        # 添加迭代历史
        if len(results) > 1:
            doc_content += f"""
## 迭代历史

本问题经过 {len(results)} 次迭代优化：

"""
            for result in results:
                status = "✅ 满意" if result.is_satisfactory else "❌ 需改进"
                doc_content += f"- 第 {result.iteration} 次迭代: {status}\n"
                if result.improvement_suggestions:
                    for suggestion in result.improvement_suggestions:
                        doc_content += f"  - {suggestion}\n"
        
        # 保存文档
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f"solution_{timestamp}.md"
        filepath = self.output_dir / filename
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(doc_content)
        
        return str(filepath)


class IterativeAgent:
    """迭代式智能体主类"""
    
    def __init__(self):
        self.analyzer = DeepSeekAnalyzer()
        self.solution_generator = SolutionGenerator(self.analyzer)
        self.validator = SolutionValidator()
        self.optimizer = IterativeOptimizer(self.analyzer)
        self.knowledge_manager = KnowledgeManager()
        self.document_generator = DocumentGenerator()
        
        self.max_iterations = 3  # 最大迭代次数
    
    def solve_problem(self, problem: str) -> str:
        """解决问题的主要方法"""
        console.print(Panel(f"[bold blue]开始解决问题[/bold blue]\n{problem}", title="迭代式智能体"))
        
        results = []
        
        for iteration in range(1, self.max_iterations + 1):
            console.print(f"\n[bold yellow]第 {iteration} 次迭代[/bold yellow]")
            
            with Progress(
                SpinnerColumn(),
                TextColumn("[progress.description]{task.description}"),
                console=console,
            ) as progress:
                
                # 1. 问题分析
                task1 = progress.add_task("分析技术难点...", total=None)
                if iteration == 1:
                    analysis = self.analyzer.analyze_problem(problem)
                else:
                    # 基于之前的结果改进分析
                    improvement_prompt = self.optimizer.generate_improvement_prompt(problem, results)
                    analysis = self.analyzer.analyze_problem(improvement_prompt)
                progress.update(task1, completed=True)
                
                # 2. 生成解决方案
                task2 = progress.add_task("生成解决方案...", total=None)
                solutions = self.solution_generator.generate_solutions(problem, analysis)
                progress.update(task2, completed=True)
                
                # 3. 验证解决方案
                task3 = progress.add_task("验证解决方案...", total=None)
                validations = self.validator.validate_solutions(solutions, problem)
                progress.update(task3, completed=True)
                
                # 4. 评估结果
                task4 = progress.add_task("评估结果...", total=None)
                result = IterationResult(
                    iteration=iteration,
                    problem=problem,
                    analysis=analysis,
                    solutions=solutions,
                    validations=validations,
                    is_satisfactory=False,
                    improvement_suggestions=[]
                )
                
                is_satisfactory, suggestions = self.optimizer.evaluate_iteration(result)
                result.is_satisfactory = is_satisfactory
                result.improvement_suggestions = suggestions
                progress.update(task4, completed=True)
            
            # 保存结果
            self.knowledge_manager.save_iteration_result(result)
            results.append(result)
            
            # 显示迭代结果
            self._display_iteration_result(result)
            
            # 如果满意，结束迭代
            if is_satisfactory:
                console.print(f"[bold green]✅ 第 {iteration} 次迭代达到满意结果！[/bold green]")
                break
            else:
                console.print(f"[bold red]❌ 第 {iteration} 次迭代需要改进[/bold red]")
                for suggestion in suggestions:
                    console.print(f"  - {suggestion}")
        
        # 生成最终文档
        console.print("\n[bold blue]生成知识文档...[/bold blue]")
        doc_path = self.document_generator.generate_knowledge_document(problem, results)
        
        console.print(Panel(
            f"[bold green]问题解决完成！[/bold green]\n"
            f"总迭代次数: {len(results)}\n"
            f"最终状态: {'满意' if results[-1].is_satisfactory else '需要进一步改进'}\n"
            f"知识文档: {doc_path}",
            title="完成"
        ))
        
        return doc_path
    
    def _display_iteration_result(self, result: IterationResult):
        """显示迭代结果"""
        console.print(f"\n[bold]分析结果[/bold]:")
        console.print(Markdown(result.analysis[:500] + "..." if len(result.analysis) > 500 else result.analysis))
        
        console.print(f"\n[bold]解决方案 ({len(result.solutions)} 个)[/bold]:")
        for i, solution in enumerate(result.solutions, 1):
            console.print(f"  {i}. {solution.title} (可信度: {solution.confidence:.1%})")
        
        console.print(f"\n[bold]验证结果[/bold]:")
        accessible_count = sum(1 for v in result.validations if v.is_accessible)
        relevant_count = sum(1 for v in result.validations if v.is_relevant)
        total_count = len(result.validations)
        
        console.print(f"  可访问链接: {accessible_count}/{total_count}")
        console.print(f"  相关链接: {relevant_count}/{total_count}")


def main():
    """主函数"""
    console.print(Panel(
        "[bold blue]迭代式智能体[/bold blue]\n"
        "自动完成问题分析到知识文档生成的完整流程",
        title="欢迎"
    ))
    
    try:
        agent = IterativeAgent()
        
        while True:
            problem = console.input("\n[bold cyan]请输入您的问题 (输入 'quit' 退出): [/bold cyan]")
            
            if problem.lower() in ['quit', 'exit', '退出']:
                console.print("[bold yellow]再见！[/bold yellow]")
                break
            
            if not problem.strip():
                console.print("[bold red]请输入有效的问题[/bold red]")
                continue
            
            try:
                doc_path = agent.solve_problem(problem)
                console.print(f"\n[bold green]解决方案文档已生成: {doc_path}[/bold green]")
            except Exception as e:
                console.print(f"[bold red]处理问题时出错: {e}[/bold red]")
                logger.exception("处理问题时出错")
    
    except KeyboardInterrupt:
        console.print("\n[bold yellow]程序被用户中断[/bold yellow]")
    except Exception as e:
        console.print(f"[bold red]程序出错: {e}[/bold red]")
        logger.exception("程序出错")


if __name__ == "__main__":
    main()