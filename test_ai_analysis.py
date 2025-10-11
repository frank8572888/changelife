#!/usr/bin/env python3
"""
测试修正后的AI实现难点分析
"""

from iterative_agent import DeepSeekAnalyzer

def test_ai_implementation_analysis():
    """测试AI实现迷宫游戏的难点分析"""
    print("🤖 测试AI实现难点分析...")
    
    analyzer = DeepSeekAnalyzer()
    problem = "写一个带奖励金币还有带陷阱的好玩的迷宫"
    
    print(f"📝 问题: {problem}")
    print("⏳ 分析AI实现时可能遇到的问题和算法难点...")
    
    try:
        analysis = analyzer.analyze_problem(problem, max_retries=1)
        
        print("\n" + "="*60)
        print("🧠 AI实现难点分析结果:")
        print("="*60)
        print(analysis)
        print("="*60)
        
        # 检查是否包含AI实现相关的关键词
        analysis_lower = analysis.lower()
        ai_keywords = [
            'ai实现', 'ai可能', '算法难点', '理解偏差', '实现错误', 
            '技术障碍', '调试', '测试', '性能优化', '边界条件',
            '算法复杂度', '数据结构', '内存管理'
        ]
        
        found_keywords = [kw for kw in ai_keywords if kw in analysis_lower]
        
        print(f"\n🎯 AI实现相关关键词检测:")
        print(f"  找到的关键词: {found_keywords}")
        print(f"  关键词数量: {len(found_keywords)}")
        
        if len(found_keywords) >= 3:
            print("✅ 分析内容符合AI实现难点预判的要求！")
            return True
        else:
            print("⚠️ 分析内容可能还不够聚焦于AI实现难点")
            return False
            
    except Exception as e:
        print(f"❌ 测试失败: {e}")
        return False

if __name__ == "__main__":
    print("🧪 测试修正后的AI实现难点分析")
    print("重点：分析AI在实现过程中可能遇到的问题，用于知识注入")
    print("-" * 60)
    
    success = test_ai_implementation_analysis()
    
    print("\n" + "-" * 60)
    if success:
        print("🎉 测试成功！系统现在能正确分析AI实现难点！")
        print("💡 这些分析可以用于提前预判和知识注入策略")
    else:
        print("❌ 需要进一步调整prompt以更好地聚焦AI实现难点")