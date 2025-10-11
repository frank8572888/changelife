#!/usr/bin/env python3
"""
简单测试DeepSeek API连接
"""

import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

def test_deepseek_api():
    """测试DeepSeek API连接"""
    api_key = os.getenv("DEEPSEEK_API_KEY")
    base_url = os.getenv("DEEPSEEK_BASE_URL", "https://api.deepseek.com/v1")
    
    print(f"API Key: {api_key[:10]}..." if api_key else "No API Key")
    print(f"Base URL: {base_url}")
    
    if not api_key:
        print("❌ DEEPSEEK_API_KEY not found")
        return False
    
    try:
        client = OpenAI(
            api_key=api_key,
            base_url=base_url
        )
        
        print("🔄 测试API连接...")
        response = client.chat.completions.create(
            model="deepseek-chat",
            messages=[
                {"role": "user", "content": "Hello, please respond with 'API connection successful'"}
            ],
            max_tokens=50,
            timeout=30
        )
        
        result = response.choices[0].message.content
        print(f"✅ API响应: {result}")
        return True
        
    except Exception as e:
        print(f"❌ API连接失败: {e}")
        return False

if __name__ == "__main__":
    success = test_deepseek_api()
    if success:
        print("✅ DeepSeek API测试成功！")
    else:
        print("❌ DeepSeek API测试失败！")