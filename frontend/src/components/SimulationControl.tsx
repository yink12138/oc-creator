import React, { useState, useEffect } from 'react';
import { simulationAPI } from '../api';

interface SimulationControlProps {
  worldId: string;
  onSimulationStarted: () => void;
}

type SimulationStatus = 'idle' | 'running' | 'paused' | 'stopped';

const SimulationControl: React.FC<SimulationControlProps> = ({ worldId, onSimulationStarted }) => {
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [status, setStatus] = useState<SimulationStatus>('idle');
  const [turnCount, setTurnCount] = useState(0);

  // 定期查询推演状态
  useEffect(() => {
    if (!worldId) return;

    const checkStatus = async () => {
      try {
        const result = await simulationAPI.getStatus(worldId);
        setStatus(result.status as SimulationStatus);
        setTurnCount(result.turn_count || 0);
      } catch (err) {
        // 忽略错误，可能是推演还未开始
      }
    };

    // 初始查询
    checkStatus();

    // 定期查询状态（不管是否运行中都要查询，以便显示停止状态）
    const interval = setInterval(() => {
      checkStatus();
    }, 2000); // 每2秒查询一次

    return () => clearInterval(interval);
  }, [worldId]);

  const handleStart = async () => {
    setLoading(true);
    setError(null);

    try {
      await simulationAPI.start(worldId);
      setStatus('running');
      onSimulationStarted();
    } catch (err: any) {
      setError(err.response?.data?.detail || '启动推演失败');
    } finally {
      setLoading(false);
    }
  };

  const handlePause = async () => {
    setLoading(true);
    setError(null);

    try {
      await simulationAPI.pause(worldId);
      setStatus('paused');
    } catch (err: any) {
      setError(err.response?.data?.detail || '暂停推演失败');
    } finally {
      setLoading(false);
    }
  };

  const handleResume = async () => {
    setLoading(true);
    setError(null);

    try {
      await simulationAPI.resume(worldId);
      setStatus('running');
    } catch (err: any) {
      setError(err.response?.data?.detail || '恢复推演失败');
    } finally {
      setLoading(false);
    }
  };

  const handleStop = async () => {
    setLoading(true);
    setError(null);

    try {
      await simulationAPI.stop(worldId);
      // 立即设置状态为停止，不等待定期查询
      setStatus('stopped');
      // 强制立即查询一次状态，确保同步
      setTimeout(async () => {
        try {
          const result = await simulationAPI.getStatus(worldId);
          setStatus(result.status as SimulationStatus);
        } catch (err) {
          // 忽略错误
        }
      }, 500);
    } catch (err: any) {
      setError(err.response?.data?.detail || '停止推演失败');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="bg-gray-800/90 backdrop-blur-sm rounded-lg shadow-2xl border-2 border-purple-500/50 p-4 flex flex-col">
      <h2 className="text-lg font-bold text-yellow-300 mb-3 flex-shrink-0">🎬 推演控制</h2>

      {error && (
        <div className="mb-3 p-2 bg-red-900/50 border border-red-500 rounded text-red-200 text-xs flex-shrink-0">
          {error}
        </div>
      )}

      {/* 状态显示 */}
      <div className="mb-3 p-2 bg-gray-700/50 rounded flex-shrink-0">
        <div className="flex items-center justify-between">
          <span className="text-gray-300 text-sm">状态：</span>
          <span className={`font-semibold text-sm ${
            status === 'running' ? 'text-green-400' :
            status === 'paused' ? 'text-yellow-400' :
            status === 'stopped' ? 'text-red-400' :
            'text-gray-400'
          }`}>
            {status === 'running' ? '▶️ 运行中' :
             status === 'paused' ? '⏸️ 已暂停' :
             status === 'stopped' ? '⏹️ 已停止' :
             '⏸️ 未开始'}
          </span>
        </div>
        {status === 'running' && (
          <div className="mt-1 text-xs text-gray-400">
            推演轮数：{turnCount}
          </div>
        )}
      </div>

      {/* 控制按钮 */}
      <div className="space-y-2 flex-shrink-0">
        {status === 'idle' || status === 'stopped' ? (
          <button
            onClick={handleStart}
            disabled={loading}
            className="w-full bg-gradient-to-r from-purple-600 to-indigo-600 hover:from-purple-700 hover:to-indigo-700 text-white font-bold py-2 px-4 rounded-lg shadow-lg transition-all disabled:opacity-50 disabled:cursor-not-allowed text-sm"
          >
            {loading ? '启动中...' : '🚀 开始推演'}
          </button>
        ) : status === 'running' ? (
          <>
            <button
              onClick={handlePause}
              disabled={loading}
              className="w-full bg-yellow-600 hover:bg-yellow-700 text-white font-bold py-2 px-4 rounded-lg shadow-lg transition-all disabled:opacity-50 disabled:cursor-not-allowed text-sm"
            >
              {loading ? '暂停中...' : '⏸️ 暂停推演'}
            </button>
            <button
              onClick={handleStop}
              disabled={loading}
              className="w-full bg-red-600 hover:bg-red-700 text-white font-bold py-2 px-4 rounded-lg shadow-lg transition-all disabled:opacity-50 disabled:cursor-not-allowed text-sm"
            >
              {loading ? '停止中...' : '⏹️ 停止推演'}
            </button>
          </>
        ) : status === 'paused' ? (
          <>
            <button
              onClick={handleResume}
              disabled={loading}
              className="w-full bg-green-600 hover:bg-green-700 text-white font-bold py-2 px-4 rounded-lg shadow-lg transition-all disabled:opacity-50 disabled:cursor-not-allowed text-sm"
            >
              {loading ? '恢复中...' : '▶️ 继续推演'}
            </button>
            <button
              onClick={handleStop}
              disabled={loading}
              className="w-full bg-red-600 hover:bg-red-700 text-white font-bold py-2 px-4 rounded-lg shadow-lg transition-all disabled:opacity-50 disabled:cursor-not-allowed text-sm"
            >
              {loading ? '停止中...' : '⏹️ 停止推演'}
            </button>
          </>
        ) : null}
      </div>
      
      <p className="mt-3 text-xs text-gray-400 flex-shrink-0">
        {status === 'running' 
          ? '推演自动进行中，事件流会持续更新。'
          : status === 'paused'
          ? '推演已暂停，可以继续或停止。'
          : '点击开始推演后，DM Agent会生成开幕事件。'}
      </p>
    </div>
  );
};

export default SimulationControl;

