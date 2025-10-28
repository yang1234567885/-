"""异常体系"""

class MYAgentsException(Exception):
    """HelloAgents基础异常类"""
    pass

class LLMException(MYAgentsException):
    """LLM相关异常"""
    pass

class AgentException(MYAgentsException):
    """Agent相关异常"""
    pass

class ConfigException(MYAgentsException):
    """配置相关异常"""
    pass

class ToolException(MYAgentsException):
    """工具相关异常"""
    pass