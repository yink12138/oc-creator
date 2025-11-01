"""
模拟请求模型
"""
from pydantic import BaseModel

class SimulationStartRequest(BaseModel):
    """开始模拟请求"""
    world_id: str


class PossessRequest(BaseModel):
    """扮演角色请求"""
    world_id: str
    character_id: str
    action: str  # 用户输入的行动或对话


class InjectEventRequest(BaseModel):
    """事件投放请求"""
    world_id: str
    event_description: str  # 用户描述的事件


class WhisperRequest(BaseModel):
    """密语请求"""
    world_id: str
    character_id: str
    message: str  # 用户给OC的指令

