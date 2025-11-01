"""
OC群像剧场系统 - FastAPI后端主入口
"""
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from typing import List, Optional
from models import World, Character, WorldCreateRequest, CharacterCreateRequest, Event
from services import world_service
from orchestrator import AgentOrchestrator
from event_stream import event_stream_manager
from simulation_request import SimulationStartRequest, PossessRequest, InjectEventRequest, WhisperRequest
from simulation_manager import simulation_manager, SimulationStatus

app = FastAPI(title="OC群像剧场系统", version="0.1.0")

# 配置CORS，允许前端访问
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # React默认端口
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
async def root():
    """健康检查端点"""
    return {"message": "OC群像剧场系统 API", "status": "running"}


@app.get("/api/health")
async def health_check():
    """健康检查"""
    return {"status": "ok"}


# ========== 世界管理API ==========

@app.get("/api/world/templates", response_model=List[dict])
async def get_world_templates():
    """获取世界模板列表"""
    return world_service.get_templates()


@app.post("/api/world/create", response_model=World)
async def create_world(request: WorldCreateRequest):
    """创建世界"""
    try:
        world = world_service.create_world(request)
        return world
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.get("/api/world/{world_id}", response_model=World)
async def get_world(world_id: str):
    """获取世界信息"""
    world = world_service.get_world(world_id)
    if not world:
        raise HTTPException(status_code=404, detail="世界不存在")
    return world


@app.get("/api/worlds", response_model=List[World])
async def list_worlds():
    """列出所有世界"""
    return world_service.list_worlds()


# ========== 角色管理API ==========

@app.post("/api/world/{world_id}/character/create", response_model=Character)
async def create_character(world_id: str, request: CharacterCreateRequest):
    """创建角色"""
    try:
        character = world_service.create_character(world_id, request)
        return character
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.get("/api/character/{character_id}", response_model=Character)
async def get_character(character_id: str):
    """获取角色信息"""
    character = world_service.get_character(character_id)
    if not character:
        raise HTTPException(status_code=404, detail="角色不存在")
    return character


@app.get("/api/world/{world_id}/characters", response_model=List[Character])
async def get_world_characters(world_id: str):
    """获取世界中的所有角色"""
    if not world_service.get_world(world_id):
        raise HTTPException(status_code=404, detail="世界不存在")
    return world_service.get_world_characters(world_id)


@app.delete("/api/character/{character_id}")
async def delete_character(character_id: str):
    """删除角色"""
    try:
        success = world_service.delete_character(character_id)
        if not success:
            raise HTTPException(status_code=404, detail="角色不存在")
        return {"success": True, "message": "角色已删除"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"删除角色失败: {str(e)}")


# ========== 模拟系统API ==========

@app.post("/api/simulation/start")
async def start_simulation(request: SimulationStartRequest):
    """开始模拟 - 启动持续推演"""
    try:
        world_id = request.world_id
        # 验证世界是否存在
        world = world_service.get_world(world_id)
        if not world:
            raise HTTPException(status_code=404, detail="世界不存在")
        
        # 检查是否有角色
        characters = world_service.get_world_characters(world_id)
        if len(characters) < 1:
            raise HTTPException(status_code=400, detail="至少需要一个角色才能开始模拟")
        
        # 检查推演状态
        current_status = simulation_manager.get_status(world_id)
        if current_status == SimulationStatus.RUNNING:
            raise HTTPException(status_code=400, detail="推演已在运行中")
        
        # 开始持续推演
        simulation_manager.start_simulation(world_id)
        
        return {
            "success": True,
            "message": "推演已开始",
            "status": "running"
        }
    except HTTPException:
        raise
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"启动推演失败: {str(e)}")


@app.post("/api/simulation/pause")
async def pause_simulation(request: SimulationStartRequest):
    """暂停推演"""
    try:
        world_id = request.world_id
        simulation_manager.pause_simulation(world_id)
        return {
            "success": True,
            "message": "推演已暂停",
            "status": "paused"
        }
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"暂停推演失败: {str(e)}")


@app.post("/api/simulation/resume")
async def resume_simulation(request: SimulationStartRequest):
    """恢复推演"""
    try:
        world_id = request.world_id
        simulation_manager.resume_simulation(world_id)
        return {
            "success": True,
            "message": "推演已恢复",
            "status": "running"
        }
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"恢复推演失败: {str(e)}")


@app.post("/api/simulation/stop")
async def stop_simulation(request: SimulationStartRequest):
    """停止推演"""
    try:
        world_id = request.world_id
        simulation_manager.stop_simulation(world_id)
        return {
            "success": True,
            "message": "推演已停止",
            "status": "stopped"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"停止推演失败: {str(e)}")


@app.get("/api/simulation/{world_id}/status")
async def get_simulation_status(world_id: str):
    """获取推演状态"""
    try:
        status = simulation_manager.get_status(world_id)
        turn_count = simulation_manager.get_turn_count(world_id)
        return {
            "status": status.value,
            "turn_count": turn_count
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"获取推演状态失败: {str(e)}")


@app.get("/api/world/{world_id}/events", response_model=List[Event])
async def get_events(
    world_id: str,
    type: Optional[str] = None,
    limit: Optional[int] = None
):
    """获取世界的事件流"""
    if not world_service.get_world(world_id):
        raise HTTPException(status_code=404, detail="世界不存在")
    
    filters = {}
    if type:
        filters["type"] = type
    
    events = event_stream_manager.get_timeline(world_id, filters if filters else None)
    
    # 如果指定了limit，返回最近的事件
    if limit and limit > 0:
        events = events[-limit:]
    
    return events


@app.get("/api/world/{world_id}/events/latest", response_model=List[Event])
async def get_latest_events(world_id: str, limit: int = 10):
    """获取最近的事件"""
    if not world_service.get_world(world_id):
        raise HTTPException(status_code=404, detail="世界不存在")
    
    return event_stream_manager.get_latest_events(world_id, limit)


# ========== 用户干预API ==========

@app.post("/api/simulation/possess")
async def possess_character(request: PossessRequest):
    """用户扮演某个角色 - 用户接管OC，输入对话或行动"""
    try:
        world_id = request.world_id
        character_id = request.character_id
        action = request.action
        
        # 验证世界和角色是否存在
        world = world_service.get_world(world_id)
        if not world:
            raise HTTPException(status_code=404, detail="世界不存在")
        
        character = world_service.get_character(character_id)
        if not character:
            raise HTTPException(status_code=404, detail="角色不存在")
        
        # 获取编排器（如果推演未开始，创建一个临时编排器）
        orchestrator = simulation_manager.get_orchestrator(world_id)
        if not orchestrator:
            # 如果推演未开始，创建临时编排器（但不启动推演）
            orchestrator = AgentOrchestrator(world_id)
        
        # 检查年份限制，如果达到限制则切换到下一年
        new_year_str = simulation_manager.check_and_advance_year_if_needed(world_id, new_events_count=1)
        if new_year_str:
            world.current_time = new_year_str
        
        # 创建用户扮演事件
        import time
        from models import Event, EventType
        
        event = Event(
            id=f"event_user_possess_{int(time.time() * 1000)}",
            type=EventType.PUBLIC_INTERACTION,
            timestamp=time.time(),
            time_display=world.current_time,
            location=character.current_location or "未知地点",
            participants=[character_id],
            initiator=character_id,
            content=f"{character.name}: {action}",
            is_secret=False
        )
        
        # 添加到事件流
        event_stream_manager.add_event(world_id, event)
        
        return {
            "success": True,
            "message": f"已以{character.name}的身份执行行动",
            "event": event
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"扮演角色失败: {str(e)}")


@app.post("/api/simulation/inject-event")
async def inject_event(request: InjectEventRequest):
    """用户投放事件 - 用户添加世界事件"""
    try:
        world_id = request.world_id
        event_description = request.event_description
        
        # 验证世界是否存在
        world = world_service.get_world(world_id)
        if not world:
            raise HTTPException(status_code=404, detail="世界不存在")
        
        # 获取编排器（如果推演未开始，创建一个临时编排器）
        orchestrator = simulation_manager.get_orchestrator(world_id)
        if not orchestrator:
            orchestrator = AgentOrchestrator(world_id)
        
        # 检查年份限制，如果达到限制则切换到下一年
        new_year_str = simulation_manager.check_and_advance_year_if_needed(world_id, new_events_count=1)
        if new_year_str:
            world.current_time = new_year_str
        
        # 创建世界事件
        from models import Event, EventType
        import time
        
        event = Event(
            id=f"event_user_inject_{int(time.time() * 1000)}",
            type=EventType.WORLD_EVENT,
            timestamp=time.time(),
            time_display=world.current_time,
            location="世界",
            participants=[],
            initiator="user",  # 标记为用户投放
            content=event_description,
            is_secret=False
        )
        
        # 添加到事件流
        event_stream_manager.add_event(world_id, event)
        
        return {
            "success": True,
            "message": "事件已投放",
            "event": event
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"投放事件失败: {str(e)}")


@app.post("/api/simulation/whisper")
async def whisper_to_character(request: WhisperRequest):
    """用户密语 - 用户给OC发指令，影响其下一次行动"""
    try:
        world_id = request.world_id
        character_id = request.character_id
        message = request.message
        
        # 验证世界和角色是否存在
        world = world_service.get_world(world_id)
        if not world:
            raise HTTPException(status_code=404, detail="世界不存在")
        
        character = world_service.get_character(character_id)
        if not character:
            raise HTTPException(status_code=404, detail="角色不存在")
        
        # 获取编排器
        orchestrator = simulation_manager.get_orchestrator(world_id)
        if not orchestrator:
            raise HTTPException(status_code=400, detail="推演未开始，无法发送密语")
        
        # 找到对应的角色Agent
        character_agent = None
        for agent in orchestrator.character_agents:
            if agent.character.id == character_id:
                character_agent = agent
                break
        
        if not character_agent:
            raise HTTPException(status_code=404, detail="角色Agent不存在")
        
        # 存储密语消息到角色Agent
        import time
        if not hasattr(character_agent, 'whisper_messages'):
            character_agent.whisper_messages = []
        
        character_agent.whisper_messages.append({
            "message": message,
            "timestamp": time.time()
        })
        
        # 检查年份限制，如果达到限制则切换到下一年
        new_year_str = simulation_manager.check_and_advance_year_if_needed(world_id, new_events_count=1)
        if new_year_str:
            world.current_time = new_year_str
        
        # 创建密语确认事件
        from models import Event, EventType
        
        event = Event(
            id=f"event_user_whisper_{int(time.time() * 1000)}",
            type=EventType.INTERNAL_MONOLOGUE,
            timestamp=time.time(),
            time_display=world.current_time,
            location=character.current_location or "未知地点",
            participants=[character_id],
            initiator="user",
            content=f"[密语] 用户向{character.name}发送了指令：{message}",
            is_secret=True,  # 密语是秘密的
            secret_summary=f"用户向{character.name}发送了密语",
            internal_thought=message
        )
        
        # 添加到事件流
        event_stream_manager.add_event(world_id, event)
        
        return {
            "success": True,
            "message": f"密语已发送给{character.name}",
            "character_id": character_id
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"发送密语失败: {str(e)}")


if __name__ == "__main__":
    import uvicorn
    # 直接运行时，不使用reload（避免警告）
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=False)

