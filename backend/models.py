"""
OC群像剧场系统 - 数据模型
"""
from typing import List, Dict, Optional
from datetime import datetime
from pydantic import BaseModel, Field
from enum import Enum


class EventType(str, Enum):
    """事件类型枚举"""
    WORLD_EVENT = "world_event"
    PUBLIC_INTERACTION = "public_interaction"
    SECRET_INTERACTION = "secret_interaction"
    INTERNAL_MONOLOGUE = "internal_monologue"
    KEY_MOMENT = "key_moment"


class Location(BaseModel):
    """地点模型"""
    id: str
    name: str
    description: str


class World(BaseModel):
    """世界模型"""
    id: str
    name: str
    description: str
    core_conflict: str  # 核心冲突
    locations: List[Location] = []
    current_time: str = "公元1024年·冬"  # 当前时间
    template_type: str = "custom"  # 模板类型或"custom"
    created_at: datetime = Field(default_factory=datetime.now)


class Character(BaseModel):
    """角色模型"""
    id: str
    name: str
    gender: str
    personality: str  # 复杂性格说明
    identity: str  # 身份
    private_goal: str  # 秘密目标
    current_location: str = ""  # 当前所在地点
    relationships: Dict[str, str] = Field(default_factory=dict)  # {other_character_id: relationship_type}
    major_events: List[Dict] = Field(default_factory=list)  # [{year: str, event: str, impact: str}]
    state: Dict = Field(default_factory=dict)  # 其他状态信息
    created_at: datetime = Field(default_factory=datetime.now)


class Event(BaseModel):
    """事件模型 - 统一事件接口"""
    id: str
    type: EventType
    timestamp: float  # 时间戳
    time_display: str  # 显示时间(如"公元1024年·冬")
    location: str  # 发生地点
    participants: List[str] = []  # 参与者ID列表
    initiator: str  # 发起者ID (可以是"dm"或character_id)
    content: str  # 事件内容
    is_secret: bool = False  # 是否为秘密交互
    secret_summary: Optional[str] = None  # 秘密交互的概要
    internal_thought: Optional[str] = None  # 内心独白(如果type是internal_monologue)
    cg_image_url: Optional[str] = None  # CG图片URL(如果有)


class WorldCreateRequest(BaseModel):
    """创建世界请求"""
    name: str
    description: str
    core_conflict: str
    template_type: Optional[str] = "custom"


class CharacterCreateRequest(BaseModel):
    """创建角色请求"""
    name: str
    gender: str
    personality: str
    identity: str
    private_goal: str
    initial_relationships: Optional[Dict[str, str]] = Field(default_factory=dict)

