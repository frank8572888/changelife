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
    extracted_solution: str  # 从链接内容中提取的解决方案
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
    
    def analyze_problem(self, problem: str, max_retries: int = 3) -> str:
        """深度分析问题的技术难点 - 加强大模型调用稳定性"""
        
        # 专注于AI实现时的问题预判和算法难点分析
        prompt = f"""
请作为一个AI技术专家，深度分析AI在实现以下问题时可能遇到的挑战和算法难点：

问题：{problem}

请从AI实现的角度进行分析，重点关注：

1. **AI实现的核心算法难点**：
   - AI在理解和实现这个问题时可能遇到的算法挑战
   - 需要掌握的关键算法和数据结构
   - 算法复杂度和性能优化问题

2. **AI可能出现的理解偏差**：
   - AI可能误解问题需求的地方
   - 容易忽略的重要细节和边界条件
   - 常见的实现错误和陷阱

3. **技术实现的预判问题**：
   - AI在代码实现过程中可能遇到的技术障碍
   - 需要特别注意的技术要点
   - 可能需要额外学习的知识领域

4. **算法选择和优化难点**：
   - 不同算法方案的优缺点对比
   - 性能瓶颈和优化策略
   - 内存管理和资源分配问题

5. **调试和测试挑战**：
   - 难以发现的bug类型
   - 测试用例设计的复杂性
   - 性能测试和边界测试要点

这个分析将用于提前预判AI实现过程中的问题，并准备相应的知识注入策略。
请提供详细、具体的分析，重点关注AI实现时的潜在困难。
"""
        
        # 多次重试机制
        for attempt in range(max_retries):
            try:
                logger.info(f"尝试调用DeepSeek API (第{attempt + 1}次)")
                
                response = self.client.chat.completions.create(
                    model="deepseek-chat",
                    messages=[
                        {
                            "role": "system", 
                            "content": "你是一个资深的技术专家和架构师，擅长分析各种技术问题并提供实用的解决方案。请根据用户的具体问题提供准确、详细的技术分析。"
                        },
                        {"role": "user", "content": prompt}
                    ],
                    max_tokens=2500,  # 增加token数量获得更详细的分析
                    temperature=0.3,  # 降低温度获得更准确的回答
                    timeout=90  # 增加超时时间
                )
                
                result = response.choices[0].message.content
                if result and len(result.strip()) > 100:  # 确保获得了有意义的回答
                    logger.info("DeepSeek API调用成功")
                    return result
                else:
                    logger.warning(f"API返回内容过短，尝试重试 (第{attempt + 1}次)")
                    
            except Exception as e:
                logger.error(f"DeepSeek API调用失败 (第{attempt + 1}次): {e}")
                if attempt < max_retries - 1:
                    import time
                    time.sleep(2 ** attempt)  # 指数退避
                    continue
        
        # 所有重试都失败后，返回明确的错误信息
        logger.error("所有API调用尝试都失败了")
        return f"""
技术分析报告：

问题：{problem}

⚠️ **API调用失败通知**：
由于网络或服务问题，无法获取AI深度分析。建议：
1. 检查网络连接和API密钥配置
2. 稍后重试
3. 或手动分析问题的技术需求

**基本建议**：
- 明确问题的具体需求和约束条件
- 选择合适的技术栈和开发工具
- 分步骤实现和测试功能
- 查阅相关技术文档和最佳实践

请解决API连接问题后重新运行以获得详细的技术分析。
"""
    



class SolutionGenerator:
    """解决方案生成器"""
    
    def __init__(self, analyzer: DeepSeekAnalyzer):
        self.analyzer = analyzer
    
    def generate_solutions(self, problem: str, analysis: str, max_retries: int = 3) -> List[Solution]:
        """基于问题和分析生成解决方案 - 加强大模型调用"""
        
        # 优化的prompt，更清晰地指导AI生成解决方案
        prompt = f"""
基于以下问题和技术分析，请生成3-4个具体可行的解决方案：

问题：{problem}

技术分析：{analysis}

请为每个解决方案提供：
1. **标题**：简洁明确的方案名称
2. **描述**：详细说明这个方案的特点和适用场景
3. **实现方法**：具体的实现步骤（至少4个详细步骤）
4. **参考资源**：相关的学习资源链接（提供真实有效的链接）
5. **可信度**：基于方案的可行性和复杂度评分（0.1-1.0）

请确保：
- 解决方案与问题高度相关
- 提供的链接是真实存在的技术资源
- 实现步骤具体可操作
- 涵盖不同难度级别的方案

请以JSON格式返回：
{{
    "solutions": [
        {{
            "title": "方案标题",
            "description": "详细描述",
            "methods": ["步骤1", "步骤2", "步骤3", "步骤4"],
            "links": ["链接1", "链接2", "链接3"],
            "confidence": 0.8
        }}
    ]
}}
"""
        
        # 多次重试机制
        for attempt in range(max_retries):
            try:
                logger.info(f"尝试生成解决方案 (第{attempt + 1}次)")
                
                response = self.analyzer.client.chat.completions.create(
                    model="deepseek-chat",
                    messages=[
                        {
                            "role": "system", 
                            "content": "你是一个资深的解决方案架构师，擅长为各种技术问题提供具体可行的实现方案。请确保提供的解决方案实用、详细且与问题高度相关。"
                        },
                        {"role": "user", "content": prompt}
                    ],
                    max_tokens=4000,  # 增加token数量
                    temperature=0.4,  # 适中的创造性
                    timeout=90
                )
                
                content = response.choices[0].message.content
                if not content or len(content.strip()) < 50:
                    logger.warning(f"API返回内容过短，尝试重试 (第{attempt + 1}次)")
                    continue
                
                # 尝试解析JSON
                try:
                    # 清理可能的markdown格式
                    if "```json" in content:
                        content = content.split("```json")[1].split("```")[0]
                    elif "```" in content:
                        content = content.split("```")[1].split("```")[0]
                    
                    data = json.loads(content.strip())
                    solutions = []
                    
                    for sol in data.get("solutions", []):
                        if sol.get("title") and sol.get("description"):  # 确保有基本内容
                            solutions.append(Solution(
                                title=sol.get("title", ""),
                                description=sol.get("description", ""),
                                methods=sol.get("methods", []),
                                links=sol.get("links", []),
                                confidence=float(sol.get("confidence", 0.5)),
                                timestamp=datetime.now().isoformat()
                            ))
                    
                    if solutions:  # 确保至少有一个有效解决方案
                        logger.info(f"成功生成 {len(solutions)} 个解决方案")
                        return solutions
                    else:
                        logger.warning("解析的解决方案为空，尝试重试")
                        continue
                        
                except json.JSONDecodeError as je:
                    logger.warning(f"JSON解析失败 (第{attempt + 1}次): {je}")
                    if attempt < max_retries - 1:
                        continue
                    else:
                        # 最后一次尝试，创建基于内容的解决方案
                        return [Solution(
                            title="AI生成的解决方案",
                            description=content[:500] + "..." if len(content) > 500 else content,
                            methods=["分析AI提供的建议", "查阅相关技术文档", "实践验证方案"],
                            links=["https://stackoverflow.com", "https://github.com"],
                            confidence=0.6,
                            timestamp=datetime.now().isoformat()
                        )]
                        
            except Exception as e:
                logger.error(f"解决方案生成失败 (第{attempt + 1}次): {e}")
                if attempt < max_retries - 1:
                    import time
                    time.sleep(2 ** attempt)  # 指数退避
                    continue
        
        # 所有重试都失败
        logger.error("所有解决方案生成尝试都失败了")
        return [Solution(
            title="⚠️ 解决方案生成失败",
            description=f"由于API调用问题，无法生成针对问题'{problem}'的详细解决方案。请检查网络连接和API配置后重试。",
            methods=[
                "检查DEEPSEEK_API_KEY配置是否正确",
                "确认网络连接正常",
                "稍后重新运行程序",
                "或手动研究相关技术方案"
            ],
            links=["https://stackoverflow.com", "https://github.com", "https://docs.python.org"],
            confidence=0.3,
            timestamp=datetime.now().isoformat()
        )]


class SolutionValidator:
    """解决方案验证器 - 深度内容提取和分析"""
    
    def __init__(self, analyzer=None):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })
        self.analyzer = analyzer  # DeepSeek分析器，用于内容分析
    
    def validate_link(self, link: str) -> Tuple[bool, str]:
        """验证链接是否可访问并获取内容摘要"""
        try:
            response = self.session.get(link, timeout=15)
            if response.status_code == 200:
                soup = BeautifulSoup(response.content, 'html.parser')
                
                # 移除脚本和样式标签
                for script in soup(["script", "style"]):
                    script.decompose()
                
                # 获取页面标题
                title = soup.find('title')
                title_text = title.get_text().strip() if title else ""
                
                # 获取meta描述
                meta_desc = soup.find('meta', attrs={'name': 'description'})
                desc_text = meta_desc.get('content', '') if meta_desc else ""
                
                # 提取主要内容
                main_content = self._extract_main_content(soup)
                
                summary = f"标题: {title_text}\n描述: {desc_text}\n主要内容: {main_content[:500]}..."
                return True, summary
            else:
                return False, f"HTTP {response.status_code}"
        except Exception as e:
            return False, f"访问失败: {str(e)}"
    
    def _extract_main_content(self, soup: BeautifulSoup) -> str:
        """提取网页主要内容"""
        # 尝试找到主要内容区域
        main_selectors = [
            'main', 'article', '.content', '#content', 
            '.post-content', '.entry-content', '.article-content',
            '.documentation', '.docs', '.tutorial'
        ]
        
        main_content = ""
        for selector in main_selectors:
            elements = soup.select(selector)
            if elements:
                main_content = elements[0].get_text(separator=' ', strip=True)
                break
        
        # 如果没找到主要内容区域，使用body
        if not main_content:
            body = soup.find('body')
            if body:
                main_content = body.get_text(separator=' ', strip=True)
        
        return main_content
    
    def extract_solution_from_content(self, content: str, problem: str) -> str:
        """从内容中提取解决方案"""
        if not self.analyzer:
            return "无法分析内容：缺少分析器"
        
        # 限制内容长度，避免API调用过长
        content_snippet = content[:3000] if len(content) > 3000 else content
        
        prompt = f"""
        请从以下网页内容中提取与问题相关的具体解决方法：

        问题：{problem}

        网页内容：
        {content_snippet}

        请提取并总结：
        1. 与问题直接相关的解决步骤
        2. 关键代码示例（如果有）
        3. 重要的技术要点
        4. 注意事项和最佳实践

        如果内容与问题不相关，请说明"内容不相关"。
        请用中文回答，保持简洁明了。
        """
        
        try:
            response = self.analyzer.client.chat.completions.create(
                model="deepseek-chat",
                messages=[
                    {"role": "system", "content": "你是一个技术内容分析专家，擅长从技术文档中提取关键信息。"},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=1500,
                temperature=0.3,
                timeout=30
            )
            return response.choices[0].message.content
        except Exception as e:
            logger.error(f"内容分析失败: {e}")
            return f"内容分析失败: {str(e)}"
    
    def validate_solutions(self, solutions: List[Solution], problem: str) -> List[ValidationResult]:
        """验证解决方案中的链接并提取具体解决方案"""
        validations = []
        
        for solution in solutions:
            for link in solution.links:
                console.print(f"  🔍 分析链接: {link}")
                
                is_accessible, content_summary = self.validate_link(link)
                extracted_solution = ""
                relevance_score = 0.0
                
                if is_accessible:
                    # 提取完整内容用于解决方案分析
                    try:
                        response = self.session.get(link, timeout=15)
                        if response.status_code == 200:
                            soup = BeautifulSoup(response.content, 'html.parser')
                            # 移除脚本和样式
                            for script in soup(["script", "style"]):
                                script.decompose()
                            full_content = self._extract_main_content(soup)
                            
                            # 从内容中提取解决方案
                            extracted_solution = self.extract_solution_from_content(full_content, problem)
                            
                            # 基于提取的解决方案计算相关性
                            if "内容不相关" not in extracted_solution and "分析失败" not in extracted_solution:
                                relevance_score = self._calculate_solution_relevance(problem, extracted_solution)
                            else:
                                relevance_score = 0.1
                    except Exception as e:
                        logger.error(f"深度分析链接失败 {link}: {e}")
                        extracted_solution = f"深度分析失败: {str(e)}"
                
                is_relevant = relevance_score > 0.3
                
                validations.append(ValidationResult(
                    link=link,
                    is_accessible=is_accessible,
                    is_relevant=is_relevant,
                    content_summary=content_summary,
                    extracted_solution=extracted_solution,
                    score=relevance_score if is_accessible else 0.0
                ))
        
        return validations
    
    def _calculate_relevance(self, problem: str, content: str) -> float:
        """计算内容与问题的相关性（基础方法）"""
        if not content:
            return 0.0
        
        problem_words = set(problem.lower().split())
        content_words = set(content.lower().split())
        
        # 计算词汇重叠度
        overlap = len(problem_words.intersection(content_words))
        total_words = len(problem_words.union(content_words))
        
        return overlap / total_words if total_words > 0 else 0.0
    
    def _calculate_solution_relevance(self, problem: str, solution: str) -> float:
        """基于提取的解决方案计算相关性（更准确）"""
        if not solution or len(solution.strip()) < 50:
            return 0.1
        
        # 检查是否包含关键解决方案指标
        solution_indicators = [
            "步骤", "方法", "实现", "代码", "示例", "教程", 
            "安装", "配置", "使用", "解决", "处理", "操作"
        ]
        
        indicator_count = sum(1 for indicator in solution_indicators if indicator in solution)
        
        # 基础相关性（词汇重叠）
        base_relevance = self._calculate_relevance(problem, solution)
        
        # 解决方案质量加权
        quality_bonus = min(indicator_count * 0.1, 0.4)  # 最多加0.4分
        
        # 长度加权（更长的解决方案通常更详细）
        length_bonus = min(len(solution) / 1000 * 0.1, 0.2)  # 最多加0.2分
        
        final_score = base_relevance + quality_bonus + length_bonus
        return min(final_score, 1.0)  # 确保不超过1.0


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
        
        # 添加验证结果和提取的解决方案
        doc_content += """## 资源验证结果

| 链接 | 可访问 | 相关性 | 评分 |
|------|--------|--------|------|
"""
        
        for validation in final_result.validations:
            accessible = "✅" if validation.is_accessible else "❌"
            relevant = "✅" if validation.is_relevant else "❌"
            doc_content += f"| {validation.link} | {accessible} | {relevant} | {validation.score:.2f} |\n"
        
        # 添加从链接中提取的具体解决方案
        doc_content += "\n## 从资源中提取的解决方案\n\n"
        
        for i, validation in enumerate(final_result.validations, 1):
            if validation.is_accessible and validation.extracted_solution:
                doc_content += f"### 资源 {i}: {validation.link}\n\n"
                doc_content += f"**提取的解决方案**:\n{validation.extracted_solution}\n\n"
                doc_content += f"**相关性评分**: {validation.score:.2f}\n\n---\n\n"
        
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
        self.validator = SolutionValidator(self.analyzer)  # 传递analyzer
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