"""
OC群像剧场系统 - 推演管理器
管理推演状态和持续推演逻辑
"""
import threading
import time
import re
from typing import Dict, Optional, TYPE_CHECKING
from enum import Enum
from event_stream import event_stream_manager
from services import world_service

if TYPE_CHECKING:
    from orchestrator import AgentOrchestrator
else:
    from orchestrator import AgentOrchestrator


class SimulationStatus(str, Enum):
    """推演状态"""
    IDLE = "idle"  # 空闲/未开始
    RUNNING = "running"  # 运行中
    PAUSED = "paused"  # 暂停
    STOPPED = "stopped"  # 已停止


class SimulationManager:
    """推演管理器 - 管理持续推演"""
    
    def __init__(self):
        # 存储每个世界的推演状态和编排器
        # {world_id: {"status": SimulationStatus, "orchestrator": AgentOrchestrator, "task": asyncio.Task}}
        self.simulations: Dict[str, Dict] = {}
    
    def start_simulation(self, world_id: str) -> None:
        """开始推演"""
        if world_id in self.simulations:
            status = self.simulations[world_id].get("status")
            if status == SimulationStatus.RUNNING:
                raise ValueError("推演已在运行中")
            elif status == SimulationStatus.PAUSED:
                # 如果已暂停，恢复推演
                self.resume_simulation(world_id)
                return
        
        # 创建新的编排器
        orchestrator = AgentOrchestrator(world_id)
        
        # 先执行初始推演（开幕事件和角色反应）
        print(f"[推演] 世界 {world_id} 开始初始推演")
        initial_events = orchestrator.start_simulation()
        event_stream_manager.add_events(world_id, initial_events)
        print(f"[推演] 世界 {world_id} 初始推演完成，生成了 {len(initial_events)} 个事件")
        
        # 获取角色数量
        characters = world_service.get_world_characters(world_id)
        character_count = len(characters)
        max_events_per_year = character_count * 3  # 每年最多生成人数*3的事件
        
        # 获取当前年份
        world = world_service.get_world(world_id)
        current_year_str = world.current_time if world else "公元1024年·冬"
        
        # 提取起始年份数字（用于计算经过的年数）
        start_year_match = re.search(r'(\d+)', current_year_str)
        start_year = int(start_year_match.group(1)) if start_year_match else 1024
        
        # 先设置推演状态和配置
        self.simulations[world_id] = {
            "status": SimulationStatus.RUNNING,
            "orchestrator": orchestrator,
            "thread": None,  # 稍后设置
            "turn_count": 0,
            "max_turns": 50,  # 最大推演轮数，防止无限循环
            "character_count": character_count,
            "max_events_per_year": max_events_per_year,
            "current_year_str": current_year_str,  # 当前年份字符串
            "start_year": start_year  # 起始年份（用于计算经过的年数）
        }
        
        # 在后台线程中运行持续推演
        def run_simulation():
            print(f"[推演] 世界 {world_id} 持续推演线程启动")
            self._run_continuous_simulation(world_id, orchestrator)
            print(f"[推演] 世界 {world_id} 持续推演线程退出")
        
        thread = threading.Thread(target=run_simulation, daemon=True)
        thread.start()
        
        # 更新线程引用
        self.simulations[world_id]["thread"] = thread
    
    def _run_continuous_simulation(self, world_id: str, orchestrator: AgentOrchestrator):
        """持续推演循环（在后台线程中运行）"""
        print(f"[推演] 世界 {world_id} 进入持续推演循环")
        loop_count = 0
        try:
            while True:
                loop_count += 1
                print(f"[推演] 世界 {world_id} 循环第 {loop_count} 次迭代")
                
                # 检查状态
                if world_id not in self.simulations:
                    print(f"[推演] 世界 {world_id} 不在simulations中，退出循环")
                    break
                
                status = self.simulations[world_id].get("status")
                print(f"[推演] 世界 {world_id} 当前状态: {status}")
                if status != SimulationStatus.RUNNING:
                    print(f"[推演] 世界 {world_id} 状态不是RUNNING，退出循环")
                    break
                
                # 检查是否达到最大轮数
                turn_count = self.simulations[world_id].get("turn_count", 0)
                max_turns = self.simulations[world_id].get("max_turns", 50)
                print(f"[推演] 世界 {world_id} 当前轮数: {turn_count}/{max_turns}")
                if turn_count >= max_turns:
                    print(f"[推演] 世界 {world_id} 达到最大轮数，停止推演")
                    self.stop_simulation(world_id)
                    break
                
                # 再次检查状态（在执行推演前）
                status = self.simulations[world_id].get("status")
                if status != SimulationStatus.RUNNING:
                    print(f"[推演] 世界 {world_id} 在执行前检查到状态已变为 {status}，退出循环")
                    break
                
                # 获取最近的事件作为上下文
                recent_events = event_stream_manager.get_latest_events(world_id, limit=10)
                print(f"[推演] 世界 {world_id} 获取到 {len(recent_events)} 个最近事件")
                
                # 执行一轮推演
                try:
                    print(f"[推演] 世界 {world_id} 开始执行第 {turn_count + 1} 轮推演")
                    new_events = orchestrator.execute_turn(recent_events)
                    
                    # 执行后立即检查状态
                    status = self.simulations[world_id].get("status")
                    if status != SimulationStatus.RUNNING:
                        print(f"[推演] 世界 {world_id} 在执行后检查到状态已变为 {status}，退出循环")
                        break
                    
                    print(f"[推演] 世界 {world_id} 第 {turn_count + 1} 轮推演完成，生成 {len(new_events)} 个事件")
                    
                    if new_events:
                        # 检查年份事件限制，如果达到限制则切换到下一年
                        new_year_str = self.check_and_advance_year_if_needed(world_id, new_events_count=len(new_events))
                        
                        # 如果切换了年份，更新新事件的时间显示
                        if new_year_str:
                            for event in new_events:
                                event.time_display = new_year_str
                        
                        # 添加新事件到事件流
                        event_stream_manager.add_events(world_id, new_events)
                        self.simulations[world_id]["turn_count"] = turn_count + 1
                        print(f"[推演] 世界 {world_id} 第 {turn_count + 1} 轮生成了 {len(new_events)} 个事件，已添加到事件流")
                    else:
                        # 即使没有新事件，也增加轮数（避免卡住）
                        self.simulations[world_id]["turn_count"] = turn_count + 1
                        print(f"[推演] 世界 {world_id} 第 {turn_count + 1} 轮未生成新事件，但继续推演")
                        
                except Exception as e:
                    print(f"[推演错误] 世界 {world_id} 第 {turn_count + 1} 轮执行失败: {e}")
                    import traceback
                    traceback.print_exc()
                    # 发生错误时也增加轮数，继续推演
                    self.simulations[world_id]["turn_count"] = turn_count + 1
                
                # 推演间隔（避免太快，使用可中断的sleep）
                print(f"[推演] 世界 {world_id} 等待2秒后继续下一轮...")
                # 使用循环实现可中断的sleep，每0.5秒检查一次状态
                sleep_remaining = 2.0
                while sleep_remaining > 0:
                    status = self.simulations[world_id].get("status")
                    if status != SimulationStatus.RUNNING:
                        print(f"[推演] 世界 {world_id} 在等待期间检测到状态已变为 {status}，退出循环")
                        break
                    sleep_time = min(0.5, sleep_remaining)
                    time.sleep(sleep_time)
                    sleep_remaining -= sleep_time
                
                # 如果状态不是RUNNING，退出循环
                if world_id in self.simulations:
                    status = self.simulations[world_id].get("status")
                    if status != SimulationStatus.RUNNING:
                        break
                
        except Exception as e:
            print(f"[推演严重错误] 世界 {world_id}: {e}")
            import traceback
            traceback.print_exc()
            if world_id in self.simulations:
                self.simulations[world_id]["status"] = SimulationStatus.STOPPED
    
    def pause_simulation(self, world_id: str) -> None:
        """暂停推演"""
        if world_id not in self.simulations:
            raise ValueError("推演不存在")
        
        status = self.simulations[world_id].get("status")
        if status != SimulationStatus.RUNNING:
            raise ValueError(f"推演状态为 {status}，无法暂停")
        
        self.simulations[world_id]["status"] = SimulationStatus.PAUSED
    
    def resume_simulation(self, world_id: str) -> None:
        """恢复推演"""
        if world_id not in self.simulations:
            raise ValueError("推演不存在")
        
        status = self.simulations[world_id].get("status")
        if status != SimulationStatus.PAUSED:
            raise ValueError(f"推演状态为 {status}，无法恢复")
        
        # 重新创建推演线程
        orchestrator = self.simulations[world_id]["orchestrator"]
        
        def run_simulation():
            self._run_continuous_simulation(world_id, orchestrator)
        
        thread = threading.Thread(target=run_simulation, daemon=True)
        thread.start()
        
        self.simulations[world_id]["status"] = SimulationStatus.RUNNING
        self.simulations[world_id]["thread"] = thread
    
    def stop_simulation(self, world_id: str) -> None:
        """停止推演"""
        if world_id not in self.simulations:
            return
        
        # 设置状态为停止，循环会自动退出
        self.simulations[world_id]["status"] = SimulationStatus.STOPPED
    
    def get_status(self, world_id: str) -> SimulationStatus:
        """获取推演状态"""
        if world_id not in self.simulations:
            return SimulationStatus.IDLE
        
        return self.simulations[world_id].get("status", SimulationStatus.IDLE)
    
    def get_turn_count(self, world_id: str) -> int:
        """获取推演轮数"""
        if world_id not in self.simulations:
            return 0
        
        return self.simulations[world_id].get("turn_count", 0)
    
    def get_orchestrator(self, world_id: str) -> Optional['AgentOrchestrator']:
        """获取编排器（用于用户干预功能）"""
        if world_id not in self.simulations:
            return None
        return self.simulations[world_id].get("orchestrator")
    
    def check_and_advance_year_if_needed(self, world_id: str, new_events_count: int = 1) -> Optional[str]:
        """
        检查年份事件限制，如果达到限制则切换到下一年
        返回新的年份字符串（如果切换了），否则返回None
        """
        if world_id not in self.simulations:
            return None
        
        current_year_str = self.simulations[world_id].get("current_year_str")
        if not current_year_str:
            return None
        
        max_events_per_year = self.simulations[world_id].get("max_events_per_year", 999)
        events_this_year = event_stream_manager.count_events_by_year(world_id, current_year_str)
        
        # 如果加上新事件会超过限制，切换到下一年
        if events_this_year + new_events_count > max_events_per_year:
            old_year_str = current_year_str
            new_year_str = self._advance_year(current_year_str)
            world = world_service.get_world(world_id)
            if world:
                world.current_time = new_year_str
                self.simulations[world_id]["current_year_str"] = new_year_str
                print(f"[推演] 世界 {world_id} 达到年份事件限制，时间已更新为: {new_year_str}")
                
                # 检查是否需要生成定期世界广播（每隔3年）
                self._check_and_generate_periodic_broadcast(world_id, old_year_str, new_year_str)
            
            return new_year_str
        
        return None
    
    def _check_and_generate_periodic_broadcast(self, world_id: str, old_year_str: str, new_year_str: str):
        """
        检查是否需要生成定期世界广播（每隔3年）
        如果从起始年份到现在已经过了3的倍数年，生成广播事件
        """
        # 提取新旧年份数字
        old_year_match = re.search(r'(\d+)', old_year_str)
        new_year_match = re.search(r'(\d+)', new_year_str)
        
        if not old_year_match or not new_year_match:
            return
        
        old_year = int(old_year_match.group(1))
        new_year = int(new_year_match.group(1))
        start_year = self.simulations[world_id].get("start_year", old_year)
        
        # 计算从起始年份到现在经过的年数
        years_passed = new_year - start_year
        
        # 如果经过的年数是3的倍数且大于0，生成定期广播
        if years_passed > 0 and years_passed % 3 == 0:
            print(f"[推演] 世界 {world_id} 已过去 {years_passed} 年，生成定期世界广播")
            
            world = world_service.get_world(world_id)
            orchestrator = self.simulations[world_id].get("orchestrator")
            
            if world and orchestrator:
                # 使用DM Agent生成定期广播
                broadcast_event = orchestrator.dm_agent.generate_periodic_broadcast(world, years_passed)
                
                # 添加到事件流
                event_stream_manager.add_event(world_id, broadcast_event)
                print(f"[推演] 世界 {world_id} 定期广播已添加: {broadcast_event.content[:50]}...")
    
    def _advance_year(self, year_str: str) -> str:
        """
        将年份字符串推进到下一年
        例如: "公元1024年·冬" -> "公元1025年·春"
        """
        # 提取年份数字
        match = re.search(r'(\d+)', year_str)
        if not match:
            return year_str  # 如果无法解析，返回原字符串
        
        current_year = int(match.group(1))
        new_year = current_year + 1
        
        # 替换年份数字
        new_year_str = re.sub(r'\d+', str(new_year), year_str)
        
        # 如果包含季节，切换到下一个季节（冬->春）
        if '冬' in new_year_str:
            new_year_str = new_year_str.replace('冬', '春')
        elif '春' in new_year_str:
            new_year_str = new_year_str.replace('春', '夏')
        elif '夏' in new_year_str:
            new_year_str = new_year_str.replace('夏', '秋')
        elif '秋' in new_year_str:
            new_year_str = new_year_str.replace('秋', '冬')
        
        return new_year_str


# 全局推演管理器实例
simulation_manager = SimulationManager()

