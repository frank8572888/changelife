#!/usr/bin/env python3
"""
快速测试改进后的系统
"""

from iterative_agent import DeepSeekAnalyzer
import os

def test_maze_analysis():
    """测试迷宫游戏问题分析"""
    print("🔍 测试迷宫游戏问题分析...")
    
    # 检查API密钥
    api_key = os.getenv('DEEPSEEK_API_KEY')
    if not api_key:
        print("❌ 未找到DEEPSEEK_API_KEY环境变量")
        return False
    
    print(f"✅ API密钥已配置: {api_key[:10]}...")
    
    try:
        analyzer = DeepSeekAnalyzer()
        problem = "写一个带奖励金币还有带陷阱的好玩的迷宫"
        
        print(f"📝 问题: {problem}")
        print("⏳ 正在调用DeepSeek API...")
        
        # 设置较短的超时时间进行测试
        analysis = analyzer.analyze_problem(problem, max_retries=1)
        
        print("\n📊 分析结果:")
        print("-" * 50)
        print(analysis[:500] + "..." if len(analysis) > 500 else analysis)
        print("-" * 50)
        
        # 检查相关性
        analysis_lower = analysis.lower()
        relevant_keywords = ['游戏', '迷宫', '金币', '陷阱', 'game', 'maze', 'coin', 'trap', 'pygame']
        irrelevant_keywords = ['爬虫', 'requests', 'beautifulsoup', 'html']
        
        relevant_count = sum(1 for keyword in relevant_keywords if keyword in analysis_lower)
        irrelevant_count = sum(1 for keyword in irrelevant_keywords if keyword in analysis_lower)
        
        print(f"\n🎯 相关性分析:")
        print(f"  相关关键词: {relevant_count}")
        print(f"  不相关关键词: {irrelevant_count}")
        
        if "API调用失败" in analysis:
            print("❌ API调用失败")
            return False
        elif relevant_count > 0 and irrelevant_count == 0:
            print("✅ 分析高度相关！改进成功！")
            return True
        elif relevant_count > irrelevant_count:
            print("⚠️ 分析基本相关，有改进")
            return True
        else:
            print("❌ 分析仍然不相关")
            return False
            
    except Exception as e:
        print(f"❌ 测试失败: {e}")
        return False

if __name__ == "__main__":
    print("🧪 快速测试改进后的迭代式智能体")
    print("=" * 50)
    
    success = test_maze_analysis()
    
    print("\n" + "=" * 50)
    if success:
        print("🎉 测试成功！系统改进有效！")
    else:
        print("❌ 测试失败，需要进一步调试")