import React from 'react';
import { Character } from '../types';
import { characterAPI } from '../api';

interface CharacterListProps {
  characters: Character[];
  onCharacterDeleted?: (characterId: string) => void;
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

const CharacterList: React.FC<CharacterListProps> = ({ characters, onCharacterDeleted }) => {
  const [deletingId, setDeletingId] = React.useState<string | null>(null);

  const handleDelete = async (characterId: string) => {
    if (!window.confirm('确定要删除这个角色吗？')) {
      return;
    }

    setDeletingId(characterId);
    try {
      await characterAPI.delete(characterId);
      if (onCharacterDeleted) {
        onCharacterDeleted(characterId);
      }
    } catch (err: any) {
      alert(err.response?.data?.detail || '删除角色失败');
    } finally {
      setDeletingId(null);
    }
  };

  if (characters.length === 0) {
    return (
      <div className="bg-gray-800/90 backdrop-blur-sm rounded-lg shadow-2xl border-2 border-purple-500/50 p-6 text-center text-gray-400">
        暂无角色，请先创建角色
      </div>
    );
  }

  return (
    <div className="bg-gray-800/90 backdrop-blur-sm rounded-lg shadow-2xl border-2 border-purple-500/50 p-6">
      <h2 className="text-2xl font-bold text-yellow-300 mb-6">👥 角色列表</h2>
      <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
        {characters.map((character) => (
          <div
            key={character.id}
            className="bg-gray-700/50 border border-purple-500/30 rounded-lg p-4 hover:border-purple-500 transition-colors relative"
          >
            <div className="flex items-start justify-between mb-3">
              <h3 className="text-xl font-bold text-yellow-300">{character.name}</h3>
              <div className="flex items-center gap-2">
                <span className="text-sm text-purple-300 bg-purple-900/50 px-2 py-1 rounded">
                  {character.identity}
                </span>
                <button
                  onClick={() => handleDelete(character.id)}
                  disabled={deletingId === character.id}
                  className="text-red-400 hover:text-red-300 disabled:opacity-50 px-2 py-1 rounded hover:bg-red-900/30 transition-colors"
                  title="删除角色"
                >
                  {deletingId === character.id ? '删除中...' : '🗑️'}
                </button>
              </div>
            </div>
            <div className="space-y-2 text-sm text-gray-300">
              <p><span className="text-purple-300">性别:</span> {getGenderText(character.gender)}</p>
              <p><span className="text-purple-300">性格:</span> {character.personality.substring(0, 50)}...</p>
              <p><span className="text-purple-300">秘密目标:</span> <span className="text-red-300">{character.private_goal}</span></p>
              {character.current_location && (
                <p><span className="text-purple-300">位置:</span> {character.current_location}</p>
              )}
            </div>
          </div>
        ))}
      </div>
    </div>
  );
};

export default CharacterList;

