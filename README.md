# 迭代式智能体 (Iterative Agent)

一个能够自动完成从问题分析到知识文档生成的完整流程的智能体系统。

## 🚀 功能特性

✅ **用户输入问题** - 支持自然语言描述技术需求  
✅ **AI深度分析** - 使用DeepSeek API分析技术难点和实现挑战  
✅ **自动生成解决方案** - 提供具体的方法、步骤和相关资源链接  
✅ **深度内容提取和验证** - 不仅检查链接可访问性，更重要的是从链接内容中提取具体的解决方案、代码示例和技术要点  
✅ **迭代优化机制** - 如果解决方案不够完善，自动继续思考和改进  
✅ **知识管理** - 汇总所有解决问题的知识和经验  
✅ **结构化文档生成** - 输出完整的Markdown格式解决方案文档  

## 🏗️ 系统架构

```
迭代式智能体
├── 核心引擎 (IterativeAgent)
├── 问题分析器 (DeepSeekAnalyzer) - 使用DeepSeek API
├── 解决方案生成器 (SolutionGenerator)
├── 验证器 (SolutionValidator) - 验证链接和内容
├── 迭代优化器 (IterativeOptimizer)
├── 知识管理器 (KnowledgeManager)
└── 文档生成器 (DocumentGenerator)
```

## 📦 安装依赖

```bash
pip install -r requirements.txt
```

## ⚙️ 配置

1. 复制环境变量模板：
```bash
cp .env.example .env
```

2. 编辑 `.env` 文件，添加您的DeepSeek API密钥：
```
DEEPSEEK_API_KEY=sk-your-deepseek-api-key-here
DEEPSEEK_BASE_URL=https://api.deepseek.com/v1
```

## 🎯 使用方法

### 方式1：交互式运行
```bash
python iterative_agent.py
```

### 方式2：基础演示模式
```bash
python demo.py
```

### 方式3：增强演示模式（推荐）
```bash
python enhanced_demo.py
```

### 方式4：测试模式
```bash
python test_agent.py
```

## 📝 使用示例

```python
from iterative_agent import IterativeAgent

# 创建智能体实例
agent = IterativeAgent()

# 解决问题
problem = "如何使用Python实现一个简单的Web爬虫来抓取网页数据？"
doc_path = agent.solve_problem(problem)

print(f"解决方案文档已生成: {doc_path}")
```

## 📊 输出结果

系统会生成以下文件：

- `knowledge_base/` - 存储每次迭代的详细结果（JSON格式）
- `outputs/` - 存储最终的解决方案文档（Markdown格式）

### 示例输出文档结构：

```markdown
# 问题解决方案文档

## 问题描述
[用户输入的问题]

## 技术分析
[DeepSeek AI生成的深度技术分析]

## 解决方案
### 方案 1: [解决方案标题]
**描述**: [详细描述]
**实现方法**: [具体步骤]
**参考资源**: [相关链接]
**可信度**: [评分]

## 资源验证结果
[链接可访问性和相关性验证表格]

## 从资源中提取的解决方案
### 资源 1: [链接地址]
**提取的解决方案**: [具体解决步骤]
**关键代码示例**: [代码片段]
**重要技术要点**: [技术细节]
**注意事项**: [最佳实践]
**相关性评分**: [质量评分]

## 迭代历史
[如果有多次迭代的历史记录]
```

## 🔧 核心组件说明

### DeepSeekAnalyzer
- 使用DeepSeek API进行问题的深度技术分析
- 识别核心技术难点和实现挑战
- 提供技术风险评估和复杂度分析

### SolutionGenerator
- 基于分析结果生成多个解决方案
- 每个方案包含具体实现步骤和参考资源
- 提供可信度评分

### SolutionValidator
- 验证解决方案中链接的可访问性
- **深度内容提取** - 从网页中提取具体解决方案、代码示例和技术要点
- 使用DeepSeek API分析内容与问题的相关性
- 基于解决方案质量计算智能评分

### IterativeOptimizer
- 评估当前迭代结果的满意度
- 识别需要改进的方面
- 生成下一轮迭代的改进建议

## 🎨 特色功能

1. **智能迭代** - 自动识别解决方案的不足并进行改进
2. **深度内容提取** - 从资源链接中提取具体解决方案、代码示例和技术要点
3. **智能相关性分析** - 基于提取内容的质量和相关性进行评分
4. **知识积累** - 保存所有解决过程，形成知识库
5. **美观输出** - 使用Rich库提供彩色终端界面
6. **结构化存储** - JSON格式存储详细数据，Markdown格式输出文档

## 🚦 系统要求

- Python 3.7+
- DeepSeek API密钥
- 网络连接（用于API调用和链接验证）

## 📈 性能特点

- 支持最多3次迭代优化
- 自动超时处理和错误恢复
- 并发链接验证
- 内存友好的数据处理

## 🤝 贡献

欢迎提交Issue和Pull Request来改进这个项目！

## 📄 许可证

MIT License