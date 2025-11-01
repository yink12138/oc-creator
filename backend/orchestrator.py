"""
OC群像剧场系统 - Agent编排器
"""
from typing import List
from models import World, Character, Event
from agents import DMAgent, CharacterAgent
from services import world_service


class AgentOrchestrator:
    """Agent编排器 - 管理多个Agent的执行"""
    
    def __init__(self, world_id: str):
        self.world_id = world_id
        self.world = world_service.get_world(world_id)
        if not self.world:
            raise ValueError(f"世界 {world_id} 不存在")
        
        # 创建DM Agent
        self.dm_agent = DMAgent()
        
        # 创建所有角色的Agent
        self.character_agents: List[CharacterAgent] = []
        characters = world_service.get_world_characters(world_id)
        for character in characters:
            agent = CharacterAgent(character, self.world)
            self.character_agents.append(agent)
    
    def start_simulation(self) -> List[Event]:
        """
        开始模拟 - 生成开幕事件并让所有角色反应
        返回生成的事件列表
        """
        events = []
        
        # 1. DM生成开幕事件
        inciting_event = self.dm_agent.generate_inciting_incident(self.world)
        events.append(inciting_event)
        
        # 2. 将所有角色Agent对开幕事件做出反应
        for agent in self.character_agents:
            reaction_event = agent.react_to_event(inciting_event, recent_events=events)
            if reaction_event:
                events.append(reaction_event)
        
        return events
    
    def execute_turn(self, recent_events: List[Event] = None) -> List[Event]:
        """
        执行一轮 - 让所有角色根据最近事件做出反应，并检测角色间交互
        返回生成的新事件列表
        """
        if recent_events is None:
            recent_events = []
        
        new_events = []
        
        # 1. 检测角色间交互（同一地点的角色可以对话）
        try:
            interaction_events = self._detect_character_interactions(recent_events)
            new_events.extend(interaction_events)
        except Exception as e:
            print(f"[交互检测错误] {e}")
            import traceback
            traceback.print_exc()
        
        # 2. 每个角色根据最近事件做出反应
        # 如果没有最近事件，使用世界当前状态作为触发
        if recent_events:
            trigger_event = recent_events[-1]  # 使用最后一个事件作为触发
        else:
            # 如果没有事件，创建一个虚拟的世界状态事件作为触发
            from models import Event, EventType
            import time
            trigger_event = Event(
                id="world_state_trigger",
                type=EventType.WORLD_EVENT,
                timestamp=time.time(),
                time_display=self.world.current_time,
                location="世界",
                participants=[],
                initiator="dm",
                content=f"世界正在发展中：{self.world.core_conflict}",
                is_secret=False
            )
        
        for agent in self.character_agents:
            try:
                reaction_event = agent.react_to_event(trigger_event, recent_events=recent_events)
                if reaction_event:
                    new_events.append(reaction_event)
            except Exception as e:
                print(f"[角色反应错误] {agent.character.name}: {e}")
                import traceback
                traceback.print_exc()
        
        return new_events
    
    def _detect_character_interactions(self, recent_events: List[Event] = None) -> List[Event]:
        """
        检测角色间交互 - 如果多个角色在同一地点，触发对话
        """
        if recent_events is None:
            recent_events = []
        
        interaction_events = []
        
        # 按地点分组角色
        location_groups = {}
        for agent in self.character_agents:
            location = agent.character.current_location
            # 如果角色没有设置地点，使用"未知地点"或默认地点
            if not location:
                # 从世界的地点列表中随机选择一个，或者使用"未知地点"
                if self.world.locations:
                    import random
                    location = random.choice(self.world.locations).name
                else:
                    location = "未知地点"
            
            if location not in location_groups:
                location_groups[location] = []
            location_groups[location].append(agent)
        
        # 对于每个有多个角色的地点，有概率触发对话
        import random
        for location, agents in location_groups.items():
            if len(agents) >= 2 and random.random() < 0.4:  # 40%概率触发对话
                # 随机选择两个角色进行对话
                try:
                    participants = random.sample(agents, min(2, len(agents)))
                    if len(participants) == 2:
                        initiator = participants[0]
                        responder = participants[1]
                        
                        # 生成对话事件
                        dialogue_event = initiator.generate_dialogue(
                            responder.character,
                            location,
                            recent_events
                        )
                        if dialogue_event:
                            interaction_events.append(dialogue_event)
                except Exception as e:
                    print(f"[对话生成错误] {location}: {e}")
        
        return interaction_events

