/**
 * TypeScript类型定义
 */

export interface World {
  id: string;
  name: string;
  description: string;
  core_conflict: string;
  locations: Location[];
  current_time: string;
  template_type: string;
  created_at: string;
}

export interface Location {
  id: string;
  name: string;
  description: string;
}

export interface Character {
  id: string;
  name: string;
  gender: string;
  personality: string;
  identity: string;
  private_goal: string;
  current_location: string;
  relationships: Record<string, string>;
  major_events: Array<{
    year: string;
    event: string;
    impact: string;
  }>;
  state: Record<string, any>;
  created_at: string;
}

export interface Event {
  id: string;
  type: 'world_event' | 'public_interaction' | 'secret_interaction' | 'internal_monologue' | 'key_moment';
  timestamp: number;
  time_display: string;
  location: string;
  participants: string[];
  initiator: string;
  content: string;
  is_secret: boolean;
  secret_summary?: string;
  internal_thought?: string;
  cg_image_url?: string;
}

export interface WorldTemplate {
  id: string;
  name: string;
  description: string;
  core_conflict: string;
  default_locations: Location[];
}

