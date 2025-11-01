"""
OC群像剧场系统 - 事件流管理
"""
from typing import List, Optional, Dict
from models import Event


class EventStreamManager:
    """事件流管理器 - 管理所有事件"""
    
    def __init__(self):
        # 使用字典存储每个世界的事件流
        # {world_id: [Event]}
        self.event_streams: Dict[str, List[Event]] = {}
    
    def add_event(self, world_id: str, event: Event) -> None:
        """添加事件到事件流"""
        if world_id not in self.event_streams:
            self.event_streams[world_id] = []
        
        self.event_streams[world_id].append(event)
        # 按时间戳排序
        self.event_streams[world_id].sort(key=lambda e: e.timestamp)
    
    def add_events(self, world_id: str, events: List[Event]) -> None:
        """批量添加事件"""
        for event in events:
            self.add_event(world_id, event)
    
    def get_timeline(self, world_id: str, filters: Optional[Dict] = None) -> List[Event]:
        """
        获取事件时间线
        filters: 过滤条件，如 {"type": "world_event", "initiator": "dm"}
        """
        if world_id not in self.event_streams:
            return []
        
        events = self.event_streams[world_id].copy()
        
        # 应用过滤条件
        if filters:
            if "type" in filters:
                events = [e for e in events if e.type == filters["type"]]
            if "initiator" in filters:
                events = [e for e in events if e.initiator == filters["initiator"]]
            if "location" in filters:
                events = [e for e in events if filters["location"] in e.location]
            if "participant" in filters:
                events = [e for e in events if filters["participant"] in e.participants]
        
        return events
    
    def get_latest_events(self, world_id: str, limit: int = 10) -> List[Event]:
        """获取最近的事件"""
        if world_id not in self.event_streams:
            return []
        
        events = self.event_streams[world_id]
        return events[-limit:] if len(events) > limit else events
    
    def clear_stream(self, world_id: str) -> None:
        """清空事件流"""
        if world_id in self.event_streams:
            self.event_streams[world_id] = []
    
    def count_events_by_year(self, world_id: str, year_str: str) -> int:
        """
        统计某个年份的事件数量
        year_str: 年份字符串，如"公元1024年·冬"
        """
        if world_id not in self.event_streams:
            return 0
        
        # 从年份字符串中提取年份数字
        import re
        match = re.search(r'(\d+)', year_str)
        if not match:
            return 0
        
        target_year = int(match.group(1))
        
        # 统计该年份的事件数
        count = 0
        for event in self.event_streams[world_id]:
            # 从事件的时间显示中提取年份
            event_year_match = re.search(r'(\d+)', event.time_display)
            if event_year_match:
                event_year = int(event_year_match.group(1))
                if event_year == target_year:
                    count += 1
        
        return count


# 全局事件流管理器实例
event_stream_manager = EventStreamManager()

