#!/bin/bash

# AI Agent Demo - API测试脚本
# 用于验证Manual Agent和LangGraph Agent的基本功能

echo "================================"
echo "AI Agent Demo - API 测试"
echo "================================"
echo ""

# 检查服务器是否运行
echo "1. 检查服务器健康状态..."
HEALTH_CHECK=$(curl -s http://localhost:8000/health)
if [ $? -eq 0 ]; then
    echo "✅ 服务器运行正常: $HEALTH_CHECK"
else
    echo "❌ 服务器未运行，请先启动后端服务器"
    exit 1
fi
echo ""

# 测试1: 简单计算 - Manual Agent
echo "================================"
echo "测试1: 简单计算 (Manual Agent)"
echo "================================"
echo "问题: What is 25 * 4?"
echo ""
RESPONSE=$(curl -s -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "What is 25 * 4?", "agent_type": "manual"}')
echo "Manual Agent 响应:"
echo "$RESPONSE" | python3 -m json.tool
echo ""

# 测试2: 简单计算 - Graph Agent
echo "================================"
echo "测试2: 简单计算 (Graph Agent)"
echo "================================"
echo "问题: What is 25 * 4?"
echo ""
RESPONSE=$(curl -s -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "What is 25 * 4?", "agent_type": "graph"}')
echo "Graph Agent 响应:"
echo "$RESPONSE" | python3 -m json.tool
echo ""

# 测试3: 搜索查询 - Manual Agent
echo "================================"
echo "测试3: 搜索查询 (Manual Agent)"
echo "================================"
echo "问题: Who is the CEO of Google?"
echo ""
RESPONSE=$(curl -s -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Who is the CEO of Google?", "agent_type": "manual"}')
echo "Manual Agent 响应:"
echo "$RESPONSE" | python3 -m json.tool
echo ""

# 测试4: 搜索查询 - Graph Agent
echo "================================"
echo "测试4: 搜索查询 (Graph Agent)"
echo "================================"
echo "问题: Who is the CEO of Google?"
echo ""
RESPONSE=$(curl -s -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Who is the CEO of Google?", "agent_type": "graph"}')
echo "Graph Agent 响应:"
echo "$RESPONSE" | python3 -m json.tool
echo ""

# 测试5: 多工具查询 - Graph Agent
echo "================================"
echo "测试5: 多工具查询 (Graph Agent)"
echo "================================"
echo "问题: Search for information about Python and then calculate 100 / 5"
echo ""
RESPONSE=$(curl -s -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Search for information about Python and then calculate 100 / 5", "agent_type": "graph"}')
echo "Graph Agent 响应:"
echo "$RESPONSE" | python3 -m json.tool
echo ""

# 测试6: 复杂计算
echo "================================"
echo "测试6: 复杂计算 (Graph Agent)"
echo "================================"
echo "问题: Calculate (100 + 50) * 2 - 25"
echo ""
RESPONSE=$(curl -s -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Calculate (100 + 50) * 2 - 25", "agent_type": "graph"}')
echo "Graph Agent 响应:"
echo "$RESPONSE" | python3 -m json.tool
echo ""

echo "================================"
echo "所有测试完成！"
echo "================================"
