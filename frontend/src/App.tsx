import React, { useState, useEffect } from 'react';
import './App.css';
import WorldCreationForm from './components/WorldCreationForm';
import CharacterCreationStage from './components/CharacterCreationStage';
import SimulationStage from './components/SimulationStage';
import { characterAPI, eventAPI } from './api';
import { Character, Event } from './types';

type AppStage = 'world_creation' | 'character_creation' | 'simulation';

function App() {
  const [stage, setStage] = useState<AppStage>('world_creation');
  const [currentWorldId, setCurrentWorldId] = useState<string | null>(null);
  const [characters, setCharacters] = useState<Character[]>([]);
  const [events, setEvents] = useState<Event[]>([]);

  // 当世界创建后，加载该世界的角色列表
  useEffect(() => {
    if (currentWorldId) {
      loadCharacters();
      loadEvents();
    }
  }, [currentWorldId]);

  const loadCharacters = async () => {
    if (!currentWorldId) return;
    try {
      const chars = await characterAPI.getWorldCharacters(currentWorldId);
      setCharacters(chars);
    } catch (err) {
      console.error('加载角色列表失败:', err);
    }
  };

  const loadEvents = async () => {
    if (!currentWorldId) return;
    try {
      const eventList = await eventAPI.getEvents(currentWorldId);
      setEvents(eventList);
    } catch (err) {
      console.error('加载事件流失败:', err);
    }
  };

  const handleSimulationStarted = () => {
    // 模拟开始后，重新加载事件
    setTimeout(() => {
      loadEvents();
    }, 1000); // 延迟1秒，确保后端已经处理完
    
    // 如果推演运行中，定期刷新事件流
    const interval = setInterval(async () => {
      if (currentWorldId) {
        try {
          const eventList = await eventAPI.getEvents(currentWorldId);
          setEvents(eventList);
        } catch (err) {
          console.error('刷新事件流失败:', err);
        }
      }
    }, 3000); // 每3秒刷新一次
    
    // 返回清理函数（但这里我们需要在组件级别管理）
    // 实际上应该在useEffect中管理
  };

  // 当推演运行时，定期刷新事件流
  useEffect(() => {
    if (!currentWorldId) return;

    const interval = setInterval(async () => {
      try {
        // 检查推演状态，如果运行中则刷新事件
        const eventList = await eventAPI.getEvents(currentWorldId);
        setEvents(eventList);
      } catch (err) {
        // 忽略错误
      }
    }, 3000); // 每3秒刷新一次

    return () => clearInterval(interval);
  }, [currentWorldId]);

  const handleWorldCreated = (worldId: string) => {
    setCurrentWorldId(worldId);
    setCharacters([]); // 重置角色列表
    setStage('character_creation'); // 创建世界后，进入角色创建阶段
    console.log('世界已创建:', worldId);
  };

  const handleCharacterCreated = (character: Character) => {
    setCharacters([...characters, character]);
    console.log('角色已创建:', character);
  };

  const handleCharacterDeleted = (characterId: string) => {
    setCharacters(characters.filter(c => c.id !== characterId));
  };

  const handleStartSimulation = () => {
    // 至少需要1个角色才能开始推演
    if (characters.length >= 1) {
      setStage('simulation');
    }
  };

  const handleReset = () => {
    setCurrentWorldId(null);
    setCharacters([]);
    setEvents([]);
    setStage('world_creation');
  };

  return (
    <div className="min-h-screen bg-gradient-to-b from-gray-900 via-gray-800 to-black text-white">
      {/* 游戏风格头部 */}
      <header className="bg-gradient-to-r from-purple-900 via-purple-800 to-indigo-900 shadow-2xl border-b-4 border-purple-500">
        <div className="max-w-7xl mx-auto py-6 px-4">
          <h1 className="text-4xl font-bold text-transparent bg-clip-text bg-gradient-to-r from-yellow-300 via-yellow-200 to-yellow-400 drop-shadow-lg">
            ⚔️ OC群像剧场系统 ⚔️
          </h1>
          <p className="text-purple-200 mt-2 text-lg">多角色互动叙事生成引擎</p>
        </div>
      </header>
      
      {/* 主内容区域 */}
      <main className="max-w-7xl mx-auto px-4">
        {stage === 'world_creation' && (
          <div className="py-8">
          <WorldCreationForm onWorldCreated={handleWorldCreated} />
            </div>
        )}

        {stage === 'character_creation' && currentWorldId && (
          <CharacterCreationStage
              worldId={currentWorldId} 
            characters={characters}
              onCharacterCreated={handleCharacterCreated}
            onCharacterDeleted={handleCharacterDeleted}
            onStartSimulation={handleStartSimulation}
            onReset={handleReset}
            />
        )}

        {stage === 'simulation' && currentWorldId && (
          <SimulationStage
                worldId={currentWorldId} 
            characters={characters}
            events={events}
                onSimulationStarted={handleSimulationStarted}
            onReset={handleReset}
            onEventsUpdated={loadEvents}
          />
        )}
      </main>
    </div>
  );
}

export default App;
