import React from 'react';
import SimulationControl from './SimulationControl';
import UserInterventionPanel from './UserInterventionPanel';
import Timeline from './Timeline';
import { Character, Event } from '../types';

interface SimulationStageProps {
  worldId: string;
  characters: Character[];
  events: Event[];
  onSimulationStarted: () => void;
  onReset: () => void;
  onEventsUpdated?: () => void;
}

// 性别英文转中文
const getGenderText = (gender: string): string => {
  const genderMap: Record<string, string> = {
    'male': '男',
    'female': '女',
    'other': '其他',
    '男': '男',
    '女': '女',
    '其他': '其他'
  };
  return genderMap[gender.toLowerCase()] || gender;
};

const SimulationStage: React.FC<SimulationStageProps> = ({
  worldId,
  characters,
  events,
  onSimulationStarted,
  onReset,
  onEventsUpdated,
}) => {
  return (
    <div className="flex flex-col h-[calc(100vh-180px)] py-4">
      {/* 阶段提示 */}
      <div className="bg-gray-800/90 backdrop-blur-sm rounded-lg shadow-2xl border-2 border-purple-500/50 p-2 mb-2 flex-shrink-0">
        <div className="flex items-center justify-between">
          <div>
            <p className="text-purple-300 font-semibold text-sm">
              🎬 推演阶段 - 世界 (ID: {worldId.substring(0, 8)}...) | {characters.length} 个角色
            </p>
          </div>
          <button
            onClick={onReset}
            className="bg-gray-700 hover:bg-gray-600 text-white text-xs font-bold py-1 px-3 rounded-lg transition-colors"
          >
            重新开始
          </button>
        </div>
      </div>

      {/* 上方区域：角色卡片 + 推演控制（30vh） */}
      <div className="flex-shrink-0 mb-2" style={{ height: '30vh', minHeight: '300px' }}>
        <div className="flex gap-4 h-full">
          {/* 左侧：角色卡片区域 - 边框在外层，跟随滚动条 */}
          <div className="flex-1 bg-gray-800/90 backdrop-blur-sm rounded-lg shadow-2xl border-2 border-purple-500/50 overflow-hidden flex flex-col">
            <div className="p-4 pb-2 flex-shrink-0 border-b border-purple-500/30">
              <h2 className="text-xl font-bold text-yellow-300">
                👥 角色卡片 ({characters.length})
              </h2>
            </div>
            <div className="flex-1 overflow-y-auto p-4 pt-2">
              {characters.length === 0 ? (
                <div className="text-center text-gray-400 py-4">
                  暂无角色
                </div>
              ) : (
                <div className="space-y-2">
                  {characters.map((character) => (
                    <div
                      key={character.id}
                      className="bg-gray-700/50 border border-purple-500/30 rounded-lg p-3 hover:border-purple-500 transition-colors"
                    >
                      <div className="flex items-start justify-between mb-2">
                        <h3 className="text-lg font-bold text-yellow-300">{character.name}</h3>
                        <span className="text-xs text-purple-300 bg-purple-900/50 px-2 py-1 rounded">
                          {character.identity}
                        </span>
                      </div>
                      <div className="space-y-1 text-xs text-gray-300">
                        <p><span className="text-purple-300">性别:</span> {getGenderText(character.gender)}</p>
                        <p><span className="text-purple-300">性格:</span> {character.personality.substring(0, 40)}...</p>
                        <p><span className="text-purple-300">秘密目标:</span> <span className="text-red-300 text-xs">{character.private_goal.substring(0, 30)}...</span></p>
                      </div>
                    </div>
                  ))}
                </div>
              )}
            </div>
          </div>

          {/* 右侧：推演控制 + 用户干预 - 可滚动 */}
          <div className="w-80 flex flex-col gap-2 overflow-y-auto">
            <div className="flex-shrink-0">
              <SimulationControl 
                worldId={worldId} 
                onSimulationStarted={onSimulationStarted}
              />
            </div>
            <div className="flex-shrink-0">
              <UserInterventionPanel
                worldId={worldId}
                characters={characters}
                onInterventionSuccess={onEventsUpdated}
              />
            </div>
          </div>
        </div>
      </div>

      {/* 下方区域：事件流（75vh，固定高度滚动容器） */}
      <div className="flex-1 min-h-0">
        <Timeline events={events} />
      </div>
    </div>
  );
};

export default SimulationStage;

