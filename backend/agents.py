"""
OC群像剧场系统 - Agent实现
"""
import os
from typing import Optional, List
from dotenv import load_dotenv
from models import World, Character, Event, EventType

# 加载环境变量
load_dotenv()

# 模拟模式：如果环境变量设置为true，或没有API key，使用模拟数据
USE_MOCK_MODE = os.getenv("USE_MOCK_MODE", "false").lower() == "true" or not os.getenv("OPENAI_API_KEY")

# 只有在非模拟模式下才导入LangChain
if not USE_MOCK_MODE:
    try:
        from langchain_openai import ChatOpenAI
        from langchain.schema import HumanMessage
    except ImportError:
        USE_MOCK_MODE = True

class DMAgent:
    """世界裁判Agent - 负责生成世界事件"""
    
    def __init__(self):
        self.use_mock = USE_MOCK_MODE
        if not self.use_mock:
            self.llm = ChatOpenAI(
                model="gpt-3.5-turbo",
                temperature=0.8,
                openai_api_key=os.getenv("OPENAI_API_KEY")
            )
    
    def generate_inciting_incident(self, world: World) -> Event:
        """
        生成开幕事件（Inciting Incident）
        根据世界的核心冲突生成第一个重要事件
        """
        # 模拟模式：使用预设的事件模板
        if self.use_mock:
            mock_events = [
                f"【{world.name}】{world.core_conflict}的事件突然爆发！{world.description}中的平静被打破。",
                f"在{world.current_time}，一个重大事件震撼了整个{world.name}。{world.core_conflict}的种子开始发芽。",
                f"突发的危机笼罩了{world.name}。{world.core_conflict}，所有人都感受到了变化的气息。",
                f"{world.name}的命运在这一刻发生了转折。{world.core_conflict}，各方势力开始行动。",
            ]
            import random
            content = random.choice(mock_events)
        else:
            prompt = f"""你是一个世界事件生成器（DM）。

世界背景：
- 名称：{world.name}
- 描述：{world.description}
- 核心冲突：{world.core_conflict}
- 当前时间：{world.current_time}

请根据核心冲突生成一个"开幕事件"（Inciting Incident）。这个事件应该：
1. 戏剧性强，能引发后续剧情
2. 与核心冲突直接相关
3. 对世界中的角色有重大影响
4. 简洁有力（50-100字）

只生成事件描述，不要生成对话或行动。格式示例：
"国王突然驾崩，未指定继承人，王宫陷入混乱。"

现在生成开幕事件："""

            try:
                response = self.llm.invoke([HumanMessage(content=prompt)])
                content = response.content.strip()
            except Exception as e:
                print(f"DMAgent API错误: {e}")
                content = f"{world.core_conflict}的事件发生了。"
        
        # 创建世界事件
        import time
        event = Event(
            id=f"event_dm_{int(time.time() * 1000)}",
            type=EventType.WORLD_EVENT,
            timestamp=time.time(),
            time_display=world.current_time,
            location="世界",
            participants=[],
            initiator="dm",
            content=content,
            is_secret=False
        )
        
        return event
    
    def generate_periodic_broadcast(self, world: World, year_passed: int) -> Event:
        """
        生成定期世界广播（每隔3年）
        根据世界背景生成符合当前时间的事件
        year_passed: 从开始推演到现在经过的年数
        """
        # 模拟模式：使用预设的事件模板
        if self.use_mock:
            mock_broadcasts = [
                f"【{world.name}世界广播】在{world.current_time}，{world.core_conflict}的形势进一步发展。{world.description}中发生了新的变化。",
                f"【{world.name}定期报告】时间来到{world.current_time}，{world.core_conflict}的影响仍在持续。各方势力都在调整策略。",
                f"【{world.name}年度总结】{world.current_time}，世界格局发生变化。{world.core_conflict}带来的冲击让所有人重新审视自己的立场。",
                f"【{world.name}时间节点】在{world.current_time}这个关键时刻，{world.core_conflict}的发展出现了新的转折点。",
            ]
            import random
            content = random.choice(mock_broadcasts)
        else:
            prompt = f"""你是一个世界事件生成器（DM）。

世界背景：
- 名称：{world.name}
- 描述：{world.description}
- 核心冲突：{world.core_conflict}
- 当前时间：{world.current_time}
- 距离推演开始已过去：{year_passed}年

这是一个"定期世界广播"事件（每隔3年出现一次）。请根据世界背景和核心冲突，生成一个符合当前时间的世界级事件。这个事件应该：
1. 反映世界的发展变化
2. 与核心冲突相关，但不一定是直接冲突
3. 可能是背景事件、趋势变化、或者世界格局的调整
4. 对所有角色都有影响或意义
5. 简洁有力（50-100字）

格式示例：
"【世界广播】三年来，王权的争夺愈发激烈，各方势力都在暗中积蓄力量。新的联盟正在形成，旧的秩序正在动摇。"

现在生成定期世界广播："""

            try:
                response = self.llm.invoke([HumanMessage(content=prompt)])
                content = response.content.strip()
            except Exception as e:
                print(f"DMAgent 定期广播API错误: {e}")
                content = f"【{world.name}世界广播】在{world.current_time}，{world.core_conflict}的形势持续发展，世界格局发生变化。"
        
        # 创建世界事件
        import time
        event = Event(
            id=f"event_dm_broadcast_{int(time.time() * 1000)}",
            type=EventType.WORLD_EVENT,
            timestamp=time.time(),
            time_display=world.current_time,
            location="世界",
            participants=[],
            initiator="dm",
            content=content,
            is_secret=False
        )
        
        return event


class CharacterAgent:
    """角色Agent - 负责生成角色的行动和对话"""
    
    def __init__(self, character: Character, world: World):
        self.character = character
        self.world = world
        self.use_mock = USE_MOCK_MODE
        if not self.use_mock:
            self.llm = ChatOpenAI(
                model="gpt-3.5-turbo",
                temperature=0.9,
                openai_api_key=os.getenv("OPENAI_API_KEY")
            )
    
    def react_to_event(self, event: Event, recent_events: List[Event] = None) -> Optional[Event]:
        """
        根据事件生成角色的反应
        返回一个新的交互事件（公开对话或行动）
        """
        if recent_events is None:
            recent_events = []
        
        # 构建最近事件的上下文（限制长度）
        recent_context = "\n".join([
            f"- {e.time_display} [{e.location}] {e.content[:100]}"
            for e in recent_events[-5:]  # 只取最近5个事件
        ])
        
        # 模拟模式：根据角色特点生成反应
        if self.use_mock:
            location = self.character.current_location or "未知地点"
            
            # 根据角色身份和性格生成不同的反应模板
            reactions = []
            
            if "将军" in self.character.identity or "骑士" in self.character.identity:
                reactions = [
                    f'在{location}握紧武器："我们必须立即采取行动！"',
                    f'在{location}召集部下，准备应对危机',
                    f'在{location}冷静分析局势："情况比我预想的更复杂。"',
                ]
            elif "公主" in self.character.identity or "皇后" in self.character.identity:
                reactions = [
                    f'在{location}感到震惊："这怎么可能..."',
                    f'在{location}决定查明真相，开始行动',
                    f'在{location}保持表面镇定，内心却波涛汹涌',
                ]
            elif "间谍" in self.character.identity or "刺客" in self.character.identity:
                reactions = [
                    f'在{location}暗中观察，寻找可利用的机会',
                    f'在{location}快速思考："这对我的计划有利。"',
                    f'在{location}准备利用这次混乱完成目标',
                ]
            else:
                reactions = [
                    f'在{location}对事件做出反应："这会影响我的计划..."',
                    f'在{location}决定采取行动',
                    f'在{location}思考下一步该怎么做',
                ]
            
            import random
            reaction_content = random.choice(reactions)
        else:
            prompt = f"""你正在扮演一个角色：{self.character.name}

角色信息：
- 身份：{self.character.identity}
- 性别：{self.character.gender}
- 性格：{self.character.personality}
- 秘密目标：{self.character.private_goal}
- 当前位置：{self.character.current_location or '未知'}

世界背景：
- {self.world.description}
- 核心冲突：{self.world.core_conflict}

刚刚发生的事件：
{event.time_display} [{event.location}] {event.content}

最近的上下文：
{recent_context if recent_context else '暂无'}

{f"⚠️ 重要提示（来自用户的密语）：{chr(10).join(['- ' + w['message'] for w in getattr(self, 'whisper_messages', [])[-3:]])}" if hasattr(self, 'whisper_messages') and getattr(self, 'whisper_messages', []) else ''}

请根据你的角色性格、秘密目标和当前事件，生成你的反应。你可以：
1. 说出你的想法（对话）
2. 描述你的行动

格式要求：
- 如果是对话，格式：在[地点]说："[你的话]"
- 如果是行动，格式：在[地点][你的行动描述]

只生成一个反应，要符合角色性格，考虑秘密目标，简洁有力（30-80字）。

现在生成你的反应："""

            try:
                response = self.llm.invoke([HumanMessage(content=prompt)])
                reaction_content = response.content.strip()
            except Exception as e:
                print(f"CharacterAgent API错误: {e}")
                reaction_content = f"{self.character.name}对事件做出了反应。"
        
        # 解析反应（简化版）
        location = self.character.current_location or "未知地点"
        if "在[" in reaction_content and "]" in reaction_content:
            # 提取地点
            start = reaction_content.find("在[") + 2
            end = reaction_content.find("]", start)
            if end > start:
                location = reaction_content[start:end]
        
        # 创建公开交互事件
        import time
        interaction_event = Event(
            id=f"event_char_{self.character.id}_{int(time.time() * 1000)}",
            type=EventType.PUBLIC_INTERACTION,
            timestamp=time.time(),
            time_display=self.world.current_time,
            location=location,
            participants=[self.character.id],
            initiator=self.character.id,
            content=f"{self.character.name}：{reaction_content}",
            is_secret=False
        )
        
        return interaction_event
    
    def generate_dialogue(self, other_character: Character, location: str, recent_events: List[Event] = None) -> Optional[Event]:
        """
        生成与其他角色的对话
        """
        if recent_events is None:
            recent_events = []
        
        # 构建最近事件的上下文
        recent_context = "\n".join([
            f"- {e.time_display} [{e.location}] {e.content[:100]}"
            for e in recent_events[-5:]
        ])
        
        # 模拟模式：生成简单对话
        if self.use_mock:
            import random
            dialogue_templates = [
                f'对{other_character.name}说："我们必须讨论一下当前的情况。"',
                f'向{other_character.name}询问："你对刚才发生的事情怎么看？"',
                f'对{other_character.name}说："我们需要合作。"',
                f'对{other_character.name}说："你有注意到什么异常吗？"',
            ]
            dialogue_content = random.choice(dialogue_templates)
        else:
            prompt = f"""你正在扮演角色：{self.character.name}

角色信息：
- 身份：{self.character.identity}
- 性格：{self.character.personality}
- 秘密目标：{self.character.private_goal}

你遇到了另一个角色：{other_character.name}（{other_character.identity}）

地点：{location}

最近的上下文：
{recent_context if recent_context else '暂无'}

请生成你与{other_character.name}的对话。格式：对{other_character.name}说："[你的话]"
要符合你的角色性格和秘密目标，简洁有力（20-50字）。

现在生成对话："""
            
            try:
                response = self.llm.invoke([HumanMessage(content=prompt)])
                dialogue_content = response.content.strip()
            except Exception as e:
                print(f"CharacterAgent对话生成错误: {e}")
                dialogue_content = f'对{other_character.name}说："我们需要谈谈。"'
        
        # 创建公开交互事件
        import time
        from models import EventType
        
        dialogue_event = Event(
            id=f"event_dialogue_{self.character.id}_{other_character.id}_{int(time.time() * 1000)}",
            type=EventType.PUBLIC_INTERACTION,
            timestamp=time.time(),
            time_display=self.world.current_time,
            location=location,
            participants=[self.character.id, other_character.id],
            initiator=self.character.id,
            content=f"{self.character.name}：{dialogue_content}",
            is_secret=False
        )
        
        return dialogue_event

