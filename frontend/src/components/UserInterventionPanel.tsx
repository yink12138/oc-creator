import React, { useState } from 'react';
import { Character } from '../types';
import { simulationAPI } from '../api';

interface UserInterventionPanelProps {
  worldId: string;
  characters: Character[];
  onInterventionSuccess?: () => void;
}

const UserInterventionPanel: React.FC<UserInterventionPanelProps> = ({
  worldId,
  characters,
  onInterventionSuccess,
}) => {
  const [activeTab, setActiveTab] = useState<'possess' | 'inject' | 'whisper'>('possess');
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [successMessage, setSuccessMessage] = useState<string | null>(null);

  // 扮演功能状态
  const [selectedCharacterId, setSelectedCharacterId] = useState<string>('');
  const [actionText, setActionText] = useState('');

  // 事件投放状态
  const [eventDescription, setEventDescription] = useState('');

  // 密语状态
  const [whisperCharacterId, setWhisperCharacterId] = useState<string>('');
  const [whisperMessage, setWhisperMessage] = useState('');

  const handlePossess = async () => {
    if (!selectedCharacterId || !actionText.trim()) {
      setError('请选择角色并输入行动');
      return;
    }

    setLoading(true);
    setError(null);

    try {
      const response = await simulationAPI.possess(worldId, selectedCharacterId, actionText);
      const characterName = characters.find(c => c.id === selectedCharacterId)?.name || '角色';
      setActionText('');
      setSelectedCharacterId('');
      setSuccessMessage(`✅ 已以${characterName}的身份执行行动`);
      setTimeout(() => setSuccessMessage(null), 3000);
      if (onInterventionSuccess) {
        onInterventionSuccess();
      }
    } catch (err: any) {
      setError(err.response?.data?.detail || '扮演角色失败');
    } finally {
      setLoading(false);
    }
  };

  const handleInjectEvent = async () => {
    if (!eventDescription.trim()) {
      setError('请输入事件描述');
      return;
    }

    setLoading(true);
    setError(null);

    try {
      await simulationAPI.injectEvent(worldId, eventDescription);
      setEventDescription('');
      setSuccessMessage('✅ 事件已成功投放');
      setTimeout(() => setSuccessMessage(null), 3000);
      if (onInterventionSuccess) {
        onInterventionSuccess();
      }
    } catch (err: any) {
      setError(err.response?.data?.detail || '投放事件失败');
    } finally {
      setLoading(false);
    }
  };

  const handleWhisper = async () => {
    if (!whisperCharacterId || !whisperMessage.trim()) {
      setError('请选择角色并输入密语');
      return;
    }

    setLoading(true);
    setError(null);

    try {
      const response = await simulationAPI.whisper(worldId, whisperCharacterId, whisperMessage);
      const characterName = characters.find(c => c.id === whisperCharacterId)?.name || '角色';
      setWhisperMessage('');
      setWhisperCharacterId('');
      setSuccessMessage(`✅ 密语已发送给${characterName}`);
      setTimeout(() => setSuccessMessage(null), 3000);
      if (onInterventionSuccess) {
        onInterventionSuccess();
      }
    } catch (err: any) {
      setError(err.response?.data?.detail || '发送密语失败');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="bg-gray-800/90 backdrop-blur-sm rounded-lg shadow-2xl border-2 border-purple-500/50 p-4">
      <h2 className="text-lg font-bold text-yellow-300 mb-3">🎭 用户干预</h2>

      {error && (
        <div className="mb-3 p-2 bg-red-900/50 border border-red-500 rounded text-red-200 text-xs">
          {error}
        </div>
      )}

      {successMessage && (
        <div className="mb-3 p-2 bg-green-900/50 border border-green-500 rounded text-green-200 text-xs">
          {successMessage}
        </div>
      )}

      {/* 标签页 */}
      <div className="flex gap-2 mb-3 border-b border-purple-500/30">
        <button
          onClick={() => {
            setActiveTab('possess');
            setError(null);
            setSuccessMessage(null);
          }}
          className={`px-3 py-1 text-xs font-semibold rounded-t transition-colors ${
            activeTab === 'possess'
              ? 'bg-purple-600 text-white'
              : 'text-gray-400 hover:text-white'
          }`}
        >
          🎭 扮演
        </button>
        <button
          onClick={() => {
            setActiveTab('inject');
            setError(null);
            setSuccessMessage(null);
          }}
          className={`px-3 py-1 text-xs font-semibold rounded-t transition-colors ${
            activeTab === 'inject'
              ? 'bg-purple-600 text-white'
              : 'text-gray-400 hover:text-white'
          }`}
        >
          ⚡ 投放事件
        </button>
        <button
          onClick={() => {
            setActiveTab('whisper');
            setError(null);
            setSuccessMessage(null);
          }}
          className={`px-3 py-1 text-xs font-semibold rounded-t transition-colors ${
            activeTab === 'whisper'
              ? 'bg-purple-600 text-white'
              : 'text-gray-400 hover:text-white'
          }`}
        >
          💬 密语
        </button>
      </div>

      {/* 扮演面板 */}
      {activeTab === 'possess' && (
        <div className="space-y-3">
          <div>
            <label className="block text-purple-200 mb-1 text-xs">选择角色</label>
            <select
              value={selectedCharacterId}
              onChange={(e) => {
                setSelectedCharacterId(e.target.value);
                setError(null);
              }}
              className="w-full bg-gray-700 text-white border border-purple-500 rounded px-2 py-1 text-sm focus:outline-none focus:ring-2 focus:ring-purple-500"
            >
              <option value="">请选择角色</option>
              {characters.map((char) => (
                <option key={char.id} value={char.id}>
                  {char.name} ({char.identity})
                </option>
              ))}
            </select>
          </div>
          <div>
            <label className="block text-purple-200 mb-1 text-xs">行动/对话</label>
            <textarea
              value={actionText}
              onChange={(e) => {
                setActionText(e.target.value);
                setError(null);
              }}
              rows={3}
              className="w-full bg-gray-700 text-white border border-purple-500 rounded px-2 py-1 text-sm focus:outline-none focus:ring-2 focus:ring-purple-500"
              placeholder="输入角色的行动或对话..."
            />
          </div>
          <button
            onClick={handlePossess}
            disabled={loading || !selectedCharacterId || !actionText.trim()}
            className="w-full bg-purple-600 hover:bg-purple-700 text-white font-bold py-2 px-4 rounded-lg transition-all disabled:opacity-50 disabled:cursor-not-allowed text-sm"
          >
            {loading ? '执行中...' : '🎭 执行扮演'}
          </button>
        </div>
      )}

      {/* 事件投放面板 */}
      {activeTab === 'inject' && (
        <div className="space-y-3">
          <div>
            <label className="block text-purple-200 mb-1 text-xs">事件描述</label>
            <textarea
              value={eventDescription}
              onChange={(e) => {
                setEventDescription(e.target.value);
                setError(null);
              }}
              rows={4}
              className="w-full bg-gray-700 text-white border border-purple-500 rounded px-2 py-1 text-sm focus:outline-none focus:ring-2 focus:ring-purple-500"
              placeholder="描述你要投放的世界事件，例如：'突然下起了暴雨'、'远方传来号角声'..."
            />
          </div>
          <button
            onClick={handleInjectEvent}
            disabled={loading || !eventDescription.trim()}
            className="w-full bg-blue-600 hover:bg-blue-700 text-white font-bold py-2 px-4 rounded-lg transition-all disabled:opacity-50 disabled:cursor-not-allowed text-sm"
          >
            {loading ? '投放中...' : '⚡ 投放事件'}
          </button>
        </div>
      )}

      {/* 密语面板 */}
      {activeTab === 'whisper' && (
        <div className="space-y-3">
          <div>
            <label className="block text-purple-200 mb-1 text-xs">选择角色</label>
            <select
              value={whisperCharacterId}
              onChange={(e) => {
                setWhisperCharacterId(e.target.value);
                setError(null);
              }}
              className="w-full bg-gray-700 text-white border border-purple-500 rounded px-2 py-1 text-sm focus:outline-none focus:ring-2 focus:ring-purple-500"
            >
              <option value="">请选择角色</option>
              {characters.map((char) => (
                <option key={char.id} value={char.id}>
                  {char.name} ({char.identity})
                </option>
              ))}
            </select>
          </div>
          <div>
            <label className="block text-purple-200 mb-1 text-xs">密语内容</label>
            <textarea
              value={whisperMessage}
              onChange={(e) => {
                setWhisperMessage(e.target.value);
                setError(null);
              }}
              rows={3}
              className="w-full bg-gray-700 text-white border border-purple-500 rounded px-2 py-1 text-sm focus:outline-none focus:ring-2 focus:ring-purple-500"
              placeholder="输入给角色的指令或提示，例如：'你应该更加谨慎'、'现在是行动的时机'..."
            />
          </div>
          <button
            onClick={handleWhisper}
            disabled={loading || !whisperCharacterId || !whisperMessage.trim()}
            className="w-full bg-green-600 hover:bg-green-700 text-white font-bold py-2 px-4 rounded-lg transition-all disabled:opacity-50 disabled:cursor-not-allowed text-sm"
          >
            {loading ? '发送中...' : '💬 发送密语'}
          </button>
        </div>
      )}

      <p className="mt-3 text-xs text-gray-400">
        {activeTab === 'possess' && '以某个角色的身份执行行动或对话'}
        {activeTab === 'inject' && '向世界投放新事件，影响所有角色'}
        {activeTab === 'whisper' && '私下给角色发送指令，影响其后续行动（需推演运行中）'}
      </p>
    </div>
  );
};

export default UserInterventionPanel;

