import React from 'react';
import CharacterCreationForm from './CharacterCreationForm';
import CharacterList from './CharacterList';
import { Character } from '../types';

interface CharacterCreationStageProps {
  worldId: string;
  characters: Character[];
  onCharacterCreated: (character: Character) => void;
  onCharacterDeleted: (characterId: string) => void;
  onStartSimulation: () => void;
  onReset: () => void;
}

const CharacterCreationStage: React.FC<CharacterCreationStageProps> = ({
  worldId,
  characters,
  onCharacterCreated,
  onCharacterDeleted,
  onStartSimulation,
  onReset,
}) => {
  return (
    <div className="py-8 space-y-6">
      {/* 阶段提示 */}
      <div className="bg-gray-800/90 backdrop-blur-sm rounded-lg shadow-2xl border-2 border-green-500/50 p-4">
        <div className="flex items-center justify-between">
          <div>
            <p className="text-green-300 font-semibold mb-1">
              ✅ 世界已创建 (ID: {worldId.substring(0, 8)}...)
            </p>
            <p className="text-gray-400 text-sm">
              📝 步骤 2/3：创建角色 - 请为你的世界添加至少一个角色
            </p>
          </div>
          <button
            onClick={onReset}
            className="bg-gray-700 hover:bg-gray-600 text-white text-sm font-bold py-2 px-4 rounded-lg transition-colors"
          >
            重新创建世界
          </button>
        </div>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {/* 左侧：角色创建表单 */}
        <div>
          <CharacterCreationForm 
            worldId={worldId} 
            onCharacterCreated={onCharacterCreated}
          />
        </div>

        {/* 右侧：角色列表 */}
        <div>
          <CharacterList 
            characters={characters} 
            onCharacterDeleted={onCharacterDeleted}
          />
        </div>
      </div>

      {/* 完成按钮 */}
      <div className="text-center">
        <button
          onClick={onStartSimulation}
          disabled={characters.length === 0}
          className="bg-gradient-to-r from-green-600 to-emerald-600 hover:from-green-700 hover:to-emerald-700 disabled:from-gray-600 disabled:to-gray-700 disabled:cursor-not-allowed text-white font-bold py-4 px-8 rounded-lg shadow-lg transition-all text-lg"
        >
          {characters.length === 0 
            ? '⚠️ 请至少创建一个角色' 
            : `✨ 完成角色创建，开始推演 (${characters.length} 个角色)`}
        </button>
        {characters.length > 0 && (
          <p className="text-gray-400 text-sm mt-2">
            你已创建 {characters.length} 个角色，可以开始推演了
          </p>
        )}
      </div>
    </div>
  );
};

export default CharacterCreationStage;

