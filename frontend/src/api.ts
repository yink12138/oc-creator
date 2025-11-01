/**
 * API客户端 - 与后端通信
 */
import axios from 'axios';

const API_BASE_URL = 'http://localhost:8000/api';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// 世界相关API
export const worldAPI = {
  // 获取世界模板列表
  getTemplates: async () => {
    const response = await api.get('/world/templates');
    return response.data;
  },

  // 创建世界
  create: async (data: {
    name: string;
    description: string;
    core_conflict: string;
    template_type?: string;
  }) => {
    const response = await api.post('/world/create', data);
    return response.data;
  },

  // 获取世界信息
  get: async (worldId: string) => {
    const response = await api.get(`/world/${worldId}`);
    return response.data;
  },

  // 列出所有世界
  list: async () => {
    const response = await api.get('/worlds');
    return response.data;
  },
};

// 角色相关API
export const characterAPI = {
  // 创建角色
  create: async (worldId: string, data: {
    name: string;
    gender: string;
    personality: string;
    identity: string;
    private_goal: string;
    initial_relationships?: Record<string, string>;
  }) => {
    const response = await api.post(`/world/${worldId}/character/create`, data);
    return response.data;
  },

  // 获取角色信息
  get: async (characterId: string) => {
    const response = await api.get(`/character/${characterId}`);
    return response.data;
  },

  // 获取世界中的所有角色
  getWorldCharacters: async (worldId: string) => {
    const response = await api.get(`/world/${worldId}/characters`);
    return response.data;
  },

  // 删除角色
  delete: async (characterId: string) => {
    const response = await api.delete(`/character/${characterId}`);
    return response.data;
  },
};

// 模拟相关API
export const simulationAPI = {
  // 开始模拟
  start: async (worldId: string) => {
    const response = await api.post('/simulation/start', { world_id: worldId });
    return response.data;
  },

  // 暂停模拟
  pause: async (worldId: string) => {
    const response = await api.post('/simulation/pause', { world_id: worldId });
    return response.data;
  },

  // 恢复模拟
  resume: async (worldId: string) => {
    const response = await api.post('/simulation/resume', { world_id: worldId });
    return response.data;
  },

  // 停止模拟
  stop: async (worldId: string) => {
    const response = await api.post('/simulation/stop', { world_id: worldId });
    return response.data;
  },

  // 获取推演状态
  getStatus: async (worldId: string) => {
    const response = await api.get(`/simulation/${worldId}/status`);
    return response.data;
  },

  // 用户扮演角色
  possess: async (worldId: string, characterId: string, action: string) => {
    const response = await api.post('/simulation/possess', {
      world_id: worldId,
      character_id: characterId,
      action: action,
    });
    return response.data;
  },

  // 投放事件
  injectEvent: async (worldId: string, eventDescription: string) => {
    const response = await api.post('/simulation/inject-event', {
      world_id: worldId,
      event_description: eventDescription,
    });
    return response.data;
  },

  // 发送密语
  whisper: async (worldId: string, characterId: string, message: string) => {
    const response = await api.post('/simulation/whisper', {
      world_id: worldId,
      character_id: characterId,
      message: message,
    });
    return response.data;
  },
};

// 事件流相关API
export const eventAPI = {
  // 获取事件流
  getEvents: async (worldId: string, filters?: { type?: string; limit?: number }) => {
    const params = new URLSearchParams();
    if (filters?.type) params.append('type', filters.type);
    if (filters?.limit) params.append('limit', filters.limit.toString());
    const queryString = params.toString();
    const url = `/world/${worldId}/events${queryString ? `?${queryString}` : ''}`;
    const response = await api.get(url);
    return response.data;
  },

  // 获取最近事件
  getLatestEvents: async (worldId: string, limit: number = 10) => {
    const response = await api.get(`/world/${worldId}/events/latest?limit=${limit}`);
    return response.data;
  },
};

export default api;

