from agent.base_agent import *
import os

# 请通过环境变量或 .env 提供真实密钥，不要写死在测试文件里
os.environ.setdefault('APP_TOKEN', '<your-dashscope-api-key>')
os.environ.setdefault('LLM_BASE_URL', 'https://dashscope.aliyuncs.com/compatible-mode/v1')
os.environ.setdefault('APP_ID', '<your-mcp-app-id>')
os.environ.setdefault('GEMINI_API_KEY', '<your-gemini-api-key>')

if __name__ == '__main__':
    agent = Agent()
    response = agent("中国的首都是那里？")