import React, { useState, useEffect } from 'react';
import { worldAPI } from '../api';
import { WorldTemplate } from '../types';
import { generateRandomWorld } from '../utils/randomData';

interface WorldCreationFormProps {
  onWorldCreated: (worldId: string) => void;
}

const WorldCreationForm: React.FC<WorldCreationFormProps> = ({ onWorldCreated }) => {
  const [templates, setTemplates] = useState<WorldTemplate[]>([]);
  const [selectedTemplate, setSelectedTemplate] = useState<string>('custom');
  const [formData, setFormData] = useState({
    name: '',
    description: '',
    core_conflict: '',
  });
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [templateLoading, setTemplateLoading] = useState(true);

  useEffect(() => {
    // 加载模板列表
    setTemplateLoading(true);
    worldAPI.getTemplates()
      .then(data => {
        setTemplates(data);
        setTemplateLoading(false);
        setError(null);
      })
      .catch(err => {
        console.error('加载模板失败:', err);
        // 不显示错误，使用空模板列表
        setTemplates([]);
        setTemplateLoading(false);
      });
  }, []);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setLoading(true);
    setError(null);

    // 前端验证
    if (!formData.name || !formData.name.trim()) {
      setError('请输入世界名称');
      setLoading(false);
      return;
    }
    
    if (!formData.description || !formData.description.trim()) {
      setError('请输入世界描述');
      setLoading(false);
      return;
    }
    
    if (!formData.core_conflict || !formData.core_conflict.trim()) {
      setError('请输入核心冲突');
      setLoading(false);
      return;
    }

    try {
      const templateType = selectedTemplate === 'custom' ? 'custom' : selectedTemplate;
      
      const world = await worldAPI.create({
        name: formData.name.trim(),
        description: formData.description.trim(),
        core_conflict: formData.core_conflict.trim(),
        template_type: templateType,
      });

      onWorldCreated(world.id);
      
      // 重置表单
      setFormData({ name: '', description: '', core_conflict: '' });
      setSelectedTemplate('custom');
    } catch (err: any) {
      console.error('创建世界失败:', err);
      
      // 更详细的错误信息
      let errorMessage = '创建世界失败';
      
      if (err.response) {
        // 服务器返回了错误响应
        if (err.response.data?.detail) {
          errorMessage = err.response.data.detail;
        } else if (err.response.status === 400) {
          errorMessage = '请求数据格式错误，请检查输入';
        } else if (err.response.status === 500) {
          errorMessage = '服务器内部错误，请稍后重试';
        } else if (err.response.status === 0 || err.response.status >= 500) {
          errorMessage = '无法连接到服务器，请检查后端服务是否运行';
        }
      } else if (err.request) {
        // 请求已发出但没有收到响应
        errorMessage = '无法连接到服务器，请检查后端服务是否运行在 http://localhost:8000';
      } else {
        // 其他错误
        errorMessage = err.message || '创建世界失败，请重试';
      }
      
      setError(errorMessage);
    } finally {
      setLoading(false);
    }
  };

  const handleRandomGenerate = () => {
    try {
      let templateToUse: WorldTemplate | undefined = undefined;
      let finalTemplateId = 'custom';
      
      if (selectedTemplate !== 'custom') {
        // 如果选择了预设模板，使用该模板
        templateToUse = templates.find(t => t.id === selectedTemplate);
        if (templateToUse) {
          finalTemplateId = selectedTemplate;
        } else {
          // 如果找不到选中的模板，使用自定义
          finalTemplateId = 'custom';
        }
      } else {
        // 如果选择了"自定义"，从预设模板中随机选一个
        if (templates.length > 0) {
          const randomTemplate = templates[Math.floor(Math.random() * templates.length)];
          templateToUse = randomTemplate;
          finalTemplateId = randomTemplate.id; // 更新为选中的模板
        }
      }
      
      // 基于模板生成随机数据
      const randomData = generateRandomWorld(templateToUse);
      
      // 验证生成的数据
      if (!randomData.name || !randomData.description || !randomData.core_conflict) {
        setError('随机生成失败：数据不完整，请重试');
        return;
      }
      
      setFormData({
        name: randomData.name,
        description: randomData.description,
        core_conflict: randomData.core_conflict,
      });
      
      // 更新模板选择
      setSelectedTemplate(finalTemplateId);
      
      setError(null);
    } catch (err: any) {
      console.error('随机生成失败:', err);
      setError('随机生成失败，请重试');
    }
  };
  
  // 当模板选择改变时，如果是预设模板，可以自动填充基础信息
  const handleTemplateChange = (templateId: string) => {
    setSelectedTemplate(templateId);
    
    // 如果选择了预设模板（不是custom），可以自动填充基础信息
    if (templateId !== 'custom') {
      const template = templates.find(t => t.id === templateId);
      if (template && !formData.name) {
        // 只在表单为空时自动填充，避免覆盖用户已输入的内容
        setFormData({
          name: template.name,
          description: template.description,
          core_conflict: template.core_conflict,
        });
      }
    }
  };

  return (
    <div className="bg-gray-800/90 backdrop-blur-sm rounded-lg shadow-2xl border-2 border-purple-500/50 p-6">
      <div className="flex items-center justify-between mb-6">
        <h2 className="text-2xl font-bold text-yellow-300">🌍 创建新世界</h2>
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
        {/* 模板选择 */}
        <div>
          <label className="block text-purple-200 mb-2">选择模板（可选）</label>
          {templateLoading ? (
            <div className="w-full bg-gray-700 text-gray-400 border border-purple-500 rounded px-4 py-2">
              加载模板中...
            </div>
          ) : (
            <select
              value={selectedTemplate}
              onChange={(e) => handleTemplateChange(e.target.value)}
              className="w-full bg-gray-700 text-white border border-purple-500 rounded px-4 py-2 focus:outline-none focus:ring-2 focus:ring-purple-500"
            >
              <option value="custom">自定义</option>
              {templates.map(template => (
                <option key={template.id} value={template.id}>
                  {template.name}
                </option>
              ))}
            </select>
          )}
        </div>

        {/* 世界名称 */}
        <div>
          <label className="block text-purple-200 mb-2">世界名称 *</label>
          <input
            type="text"
            value={formData.name}
            onChange={(e) => setFormData({ ...formData, name: e.target.value })}
            required
            className="w-full bg-gray-700 text-white border border-purple-500 rounded px-4 py-2 focus:outline-none focus:ring-2 focus:ring-purple-500"
            placeholder="例如：中世纪帝国"
          />
        </div>

        {/* 世界描述 */}
        <div>
          <label className="block text-purple-200 mb-2">世界描述 *</label>
          <textarea
            value={formData.description}
            onChange={(e) => setFormData({ ...formData, description: e.target.value })}
            required
            rows={3}
            className="w-full bg-gray-700 text-white border border-purple-500 rounded px-4 py-2 focus:outline-none focus:ring-2 focus:ring-purple-500"
            placeholder="描述这个世界的背景和设定..."
          />
        </div>

        {/* 核心冲突 */}
        <div>
          <label className="block text-purple-200 mb-2">核心冲突 *</label>
          <textarea
            value={formData.core_conflict}
            onChange={(e) => setFormData({ ...formData, core_conflict: e.target.value })}
            required
            rows={2}
            className="w-full bg-gray-700 text-white border border-purple-500 rounded px-4 py-2 focus:outline-none focus:ring-2 focus:ring-purple-500"
            placeholder="例如：王权岌岌可危，各方势力争夺王位"
          />
        </div>

        {/* 提交按钮 */}
        <button
          type="submit"
          disabled={loading}
          className="w-full bg-gradient-to-r from-purple-600 to-indigo-600 hover:from-purple-700 hover:to-indigo-700 text-white font-bold py-3 px-6 rounded-lg shadow-lg transition-all disabled:opacity-50 disabled:cursor-not-allowed"
        >
          {loading ? '创建中...' : '✨ 创建世界'}
        </button>
      </form>
    </div>
  );
};

export default WorldCreationForm;

