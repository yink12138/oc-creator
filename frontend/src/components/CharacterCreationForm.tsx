import React, { useState } from 'react';
import { characterAPI } from '../api';
import { Character } from '../types';
import { generateRandomCharacter } from '../utils/randomData';

interface CharacterCreationFormProps {
  worldId: string;
  onCharacterCreated: (character: Character) => void;
}

const CharacterCreationForm: React.FC<CharacterCreationFormProps> = ({ worldId, onCharacterCreated }) => {
  const [formData, setFormData] = useState({
    name: '',
    gender: '',
    personality: '',
    identity: '',
    private_goal: '',
    current_location: '',
  });
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const handleRandomGenerate = () => {
    const randomData = generateRandomCharacter();
    setFormData({
      ...formData,
      ...randomData,
    });
    setError(null);
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setLoading(true);
    setError(null);

    // 自定义验证
    if (!formData.gender) {
      setError('请选择性别');
      setLoading(false);
      return;
    }

    if (!formData.name || !formData.identity || !formData.personality || !formData.private_goal) {
      setError('请填写所有必填字段');
      setLoading(false);
      return;
    }

    try {
      const initial_relationships: Record<string, string> = {};
      if (formData.current_location) {
        initial_relationships.location = formData.current_location;
      }

      const character = await characterAPI.create(worldId, {
        name: formData.name,
        gender: formData.gender,
        personality: formData.personality,
        identity: formData.identity,
        private_goal: formData.private_goal,
        initial_relationships,
      });

      onCharacterCreated(character);
      
      // 重置表单
      setFormData({
        name: '',
        gender: '',
        personality: '',
        identity: '',
        private_goal: '',
        current_location: '',
      });
    } catch (err: any) {
      setError(err.response?.data?.detail || '创建角色失败');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="bg-gray-800/90 backdrop-blur-sm rounded-lg shadow-2xl border-2 border-purple-500/50 p-6">
      <div className="flex items-center justify-between mb-6">
        <h2 className="text-2xl font-bold text-yellow-300">👤 创建角色 (OC)</h2>
        <button
          type="button"
          onClick={handleRandomGenerate}
          className="bg-purple-600 hover:bg-purple-700 text-white font-bold py-2 px-4 rounded-lg transition-colors text-sm"
        >
          🎲 随机生成
        </button>
      </div>

      {error && (
        <div className="mb-4 p-3 bg-red-900/50 border border-red-500 rounded text-red-200">
          {error}
        </div>
      )}

      <form onSubmit={handleSubmit} className="space-y-4">
        {/* 角色名称 */}
        <div>
          <label className="block text-purple-200 mb-2">角色名称 *</label>
          <input
            type="text"
            value={formData.name}
            onChange={(e) => {
              setFormData({ ...formData, name: e.target.value });
              setError(null);
            }}
            className="w-full bg-gray-700 text-white border border-purple-500 rounded px-4 py-2 focus:outline-none focus:ring-2 focus:ring-purple-500"
            placeholder="例如：将军A"
          />
        </div>

        {/* 性别 */}
        <div>
          <label className="block text-purple-200 mb-2">性别 *</label>
          <select
            value={formData.gender}
            onChange={(e) => {
              setFormData({ ...formData, gender: e.target.value });
              setError(null);
            }}
            className={`w-full bg-gray-700 text-white border rounded px-4 py-2 focus:outline-none focus:ring-2 ${
              !formData.gender && error ? 'border-red-500 focus:ring-red-500' : 'border-purple-500 focus:ring-purple-500'
            }`}
          >
            <option value="">请选择性别 *</option>
            <option value="male">男</option>
            <option value="female">女</option>
            <option value="other">其他</option>
          </select>
        </div>

        {/* 身份 */}
        <div>
          <label className="block text-purple-200 mb-2">身份 *</label>
          <input
            type="text"
            value={formData.identity}
            onChange={(e) => {
              setFormData({ ...formData, identity: e.target.value });
              setError(null);
            }}
            className="w-full bg-gray-700 text-white border border-purple-500 rounded px-4 py-2 focus:outline-none focus:ring-2 focus:ring-purple-500"
            placeholder="例如：将军、公主、间谍"
          />
        </div>

        {/* 性格 */}
        <div>
          <label className="block text-purple-200 mb-2">性格描述 *</label>
          <textarea
            value={formData.personality}
            onChange={(e) => {
              setFormData({ ...formData, personality: e.target.value });
              setError(null);
            }}
            rows={3}
            className="w-full bg-gray-700 text-white border border-purple-500 rounded px-4 py-2 focus:outline-none focus:ring-2 focus:ring-purple-500"
            placeholder="详细描述角色的性格特点..."
          />
        </div>

        {/* 秘密目标 */}
        <div>
          <label className="block text-purple-200 mb-2">秘密目标 *</label>
          <textarea
            value={formData.private_goal}
            onChange={(e) => {
              setFormData({ ...formData, private_goal: e.target.value });
              setError(null);
            }}
            rows={2}
            className="w-full bg-gray-700 text-white border border-purple-500 rounded px-4 py-2 focus:outline-none focus:ring-2 focus:ring-purple-500"
            placeholder="例如：篡夺王位、查明父亲死因"
          />
        </div>

        {/* 初始位置 */}
        <div>
          <label className="block text-purple-200 mb-2">初始位置（可选）</label>
          <input
            type="text"
            value={formData.current_location}
            onChange={(e) => setFormData({ ...formData, current_location: e.target.value })}
            className="w-full bg-gray-700 text-white border border-purple-500 rounded px-4 py-2 focus:outline-none focus:ring-2 focus:ring-purple-500"
            placeholder="例如：王宫、议事厅"
          />
        </div>

        {/* 提交按钮 */}
        <button
          type="submit"
          disabled={loading}
          className="w-full bg-gradient-to-r from-purple-600 to-indigo-600 hover:from-purple-700 hover:to-indigo-700 text-white font-bold py-3 px-6 rounded-lg shadow-lg transition-all disabled:opacity-50 disabled:cursor-not-allowed"
        >
          {loading ? '创建中...' : '✨ 创建角色'}
        </button>
      </form>
    </div>
  );
};

export default CharacterCreationForm;

