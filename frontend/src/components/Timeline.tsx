import React, { useEffect, useRef } from 'react';
import { Event } from '../types';

interface TimelineProps {
  events: Event[];
}

const Timeline: React.FC<TimelineProps> = ({ events }) => {
  const scrollContainerRef = useRef<HTMLDivElement>(null);
  const lastEventIdRef = useRef<string | null>(null);
  const userScrolledRef = useRef(false);

  // 自动滚动到底部
  useEffect(() => {
    if (events.length === 0) return;

    const latestEvent = events[events.length - 1];
    const isNewEvent = latestEvent.id !== lastEventIdRef.current;

    if (isNewEvent && scrollContainerRef.current) {
      // 检查用户是否手动滚动过
      const container = scrollContainerRef.current;
      const isNearBottom = container.scrollHeight - container.scrollTop - container.clientHeight < 100;

      // 如果用户没有手动滚动，或者已经在底部附近，则自动滚动
      if (!userScrolledRef.current || isNearBottom) {
        setTimeout(() => {
          if (container) {
            container.scrollTop = container.scrollHeight;
            userScrolledRef.current = false; // 重置标志
          }
        }, 100);
      }

      lastEventIdRef.current = latestEvent.id;
    }
  }, [events]);

  // 监听用户滚动
  useEffect(() => {
    const container = scrollContainerRef.current;
    if (!container) return;

    const handleScroll = () => {
      const isAtBottom = container.scrollHeight - container.scrollTop - container.clientHeight < 50;
      // 如果用户手动滚动且不在底部，标记为用户滚动
      if (!isAtBottom) {
        userScrolledRef.current = true;
      } else {
        // 如果滚动回底部，重置标志
        userScrolledRef.current = false;
      }
    };

    container.addEventListener('scroll', handleScroll);
    return () => container.removeEventListener('scroll', handleScroll);
  }, []);

  if (events.length === 0) {
    return (
      <div className="bg-gray-800/90 backdrop-blur-sm rounded-lg shadow-2xl border-2 border-purple-500/50 p-6 h-full flex items-center justify-center text-gray-400">
        暂无事件，请先开始模拟
      </div>
    );
  }

  const getEventIcon = (type: string) => {
    switch (type) {
      case 'world_event':
        return '🌍';
      case 'public_interaction':
        return '🗣️';
      case 'secret_interaction':
        return '🤫';
      case 'internal_monologue':
        return '💭';
      case 'key_moment':
        return '🖼️';
      default:
        return '📝';
    }
  };

  const getEventColor = (type: string) => {
    switch (type) {
      case 'world_event':
        return 'border-yellow-500/50 bg-yellow-900/20';
      case 'public_interaction':
        return 'border-blue-500/50 bg-blue-900/20';
      case 'secret_interaction':
        return 'border-purple-500/50 bg-purple-900/20';
      case 'internal_monologue':
        return 'border-pink-500/50 bg-pink-900/20';
      case 'key_moment':
        return 'border-red-500/50 bg-red-900/20';
      default:
        return 'border-gray-500/50 bg-gray-900/20';
    }
  };

  return (
    <div className="bg-gray-800/90 backdrop-blur-sm rounded-lg shadow-2xl border-2 border-purple-500/50 h-full flex flex-col">
      <h2 className="text-xl font-bold text-yellow-300 p-4 pb-2 flex-shrink-0 sticky top-0 bg-gray-800/90 z-10 border-b border-purple-500/30">
        📜 世界编年史
      </h2>
      
      <div 
        ref={scrollContainerRef}
        className="flex-1 overflow-y-auto p-4 space-y-4"
        style={{ maxHeight: '100%' }}
      >
        {events.map((event, index) => (
          <div
            key={event.id}
            className={`border-l-4 ${getEventColor(event.type)} p-4 rounded-r-lg ${
              index === events.length - 1 ? 'ring-2 ring-purple-500/50' : ''
            }`}
          >
            <div className="flex items-start gap-3">
              <span className="text-2xl flex-shrink-0">{getEventIcon(event.type)}</span>
              <div className="flex-1">
                <div className="flex items-center gap-2 mb-2">
                  <span className="text-purple-300 text-sm font-semibold">
                    {event.time_display}
                  </span>
                  <span className="text-gray-400 text-sm">•</span>
                  <span className="text-blue-300 text-sm">{event.location}</span>
                </div>
                <p className="text-white leading-relaxed">{event.content}</p>
                {event.internal_thought && (
                  <p className="mt-2 text-pink-300 italic text-sm">
                    💭 {event.internal_thought}
                  </p>
                )}
              </div>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
};

export default Timeline;

