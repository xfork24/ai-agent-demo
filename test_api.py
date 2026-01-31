"""
AI Agent Demo - Python测试脚本
用于验证Manual Agent和LangGraph Agent的基本功能
"""

import requests
import json
from typing import Dict, Any

BASE_URL = "http://localhost:8000"

def print_section(title: str):
    """打印分隔线和标题"""
    print("\n" + "=" * 50)
    print(title)
    print("=" * 50)

def test_health_check() -> bool:
    """测试服务器健康状态"""
    print_section("检查服务器健康状态")
    try:
        response = requests.get(f"{BASE_URL}/health")
        if response.status_code == 200:
            print(f"✅ 服务器运行正常: {response.json()}")
            return True
        else:
            print(f"❌ 服务器响应异常: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ 无法连接到服务器: {e}")
        return False

def test_agent(question: str, agent_type: str, test_name: str):
    """测试Agent响应"""
    print_section(f"{test_name} ({agent_type.upper()} Agent)")
    print(f"问题: {question}\n")
    
    try:
        response = requests.post(
            f"{BASE_URL}/api/chat",
            json={"message": question, "agent_type": agent_type},
            headers={"Content-Type": "application/json"}
        )
        
        if response.status_code == 200:
            result = response.json()
            print(f"✅ 响应成功:")
            print(json.dumps(result, indent=2, ensure_ascii=False))
        else:
            print(f"❌ 请求失败: {response.status_code}")
            print(response.text)
    except Exception as e:
        print(f"❌ 请求异常: {e}")

def run_all_tests():
    """运行所有测试"""
    print("\n" + "=" * 50)
    print("AI Agent Demo - API 测试")
    print("=" * 50)
    
    # 检查服务器
    if not test_health_check():
        print("\n请先启动后端服务器: uvicorn app.main:app --reload --port 8000")
        return
    
    # 测试用例
    test_cases = [
        {
            "name": "测试1: 简单计算",
            "question": "What is 25 * 4?",
            "agents": ["manual", "graph"]
        },
        {
            "name": "测试2: 搜索查询",
            "question": "Who is the CEO of Google?",
            "agents": ["manual", "graph"]
        },
        {
            "name": "测试3: 多工具查询",
            "question": "Search for information about Python and then calculate 100 / 5",
            "agents": ["graph"]
        },
        {
            "name": "测试4: 复杂计算",
            "question": "Calculate (100 + 50) * 2 - 25",
            "agents": ["graph"]
        },
        {
            "name": "测试5: 天气查询",
            "question": "What is the weather in Tokyo?",
            "agents": ["manual"]
        }
    ]
    
    # 执行测试
    for test_case in test_cases:
        for agent_type in test_case["agents"]:
            test_agent(
                question=test_case["question"],
                agent_type=agent_type,
                test_name=test_case["name"]
            )
    
    print_section("所有测试完成！")

if __name__ == "__main__":
    run_all_tests()
