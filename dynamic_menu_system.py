#!/usr/bin/env python3

import time
import threading
import re
from typing import List, Dict, Any, Callable, Optional
from simple_term_menu import TerminalMenu

class DataSource:
    """数据源基类"""
    def __init__(self):
        self._callbacks = []
    
    def subscribe(self, callback: Callable[[List[Dict[str, Any]]], None]) -> None:
        """订阅数据源"""
        self._callbacks.append(callback)
    
    def unsubscribe(self, callback: Callable[[List[Dict[str, Any]]], None]) -> None:
        """取消订阅数据源"""
        self._callbacks.remove(callback)
    
    def _notify(self, data: List[Dict[str, Any]]) -> None:
        """通知所有订阅者"""
        for callback in self._callbacks:
            callback(data)

class LogFileDataSource(DataSource):
    """日志文件数据源 (tail -f 功能)"""
    def __init__(self, filename: str, regex: str):
        super().__init__()
        self._filename = filename
        self._regex = regex
        self._pattern = re.compile(regex)
        self._running = False
        self._thread = None
    
    def start(self) -> None:
        """开始监控日志文件"""
        self._running = True
        self._thread = threading.Thread(target=self._monitor, daemon=True)
        self._thread.start()
    
    def stop(self) -> None:
        """停止监控日志文件"""
        self._running = False
        if self._thread:
            self._thread.join()
    
    def _monitor(self) -> None:
        """监控日志文件的线程函数"""
        with open(self._filename, 'r') as f:
            # 移动到文件末尾
            f.seek(0, 2)
            while self._running:
                line = f.readline()
                if not line:
                    time.sleep(0.1)
                    continue
                
                match = self._pattern.match(line)
                if match:
                    data = match.groupdict()
                    # 添加时间戳
                    data['timestamp'] = time.time()
                    self._notify([data])

class DynamicMenuSystem:
    """动态菜单系统"""
    def __init__(self, terminal_menu: TerminalMenu):
        self._terminal_menu = terminal_menu
        self._menu_entries = []
        self._entry_data = {}  # 存储条目数据
        self._locked_entries = set()  # 锁定的条目
        self._priority_weights = {
            'ERROR': 100,
            'WARN': 50,
            'INFO': 25,
            'DEBUG': 10
        }
    
    def add_data_source(self, data_source: DataSource) -> None:
        """添加数据源"""
        data_source.subscribe(self._handle_data)
    
    def lock_entry(self, entry_index: int) -> None:
        """锁定特定条目"""
        if 0 <= entry_index < len(self._menu_entries):
            self._locked_entries.add(entry_index)
    
    def unlock_entry(self, entry_index: int) -> None:
        """解锁特定条目"""
        self._locked_entries.discard(entry_index)
    
    def _handle_data(self, data_list: List[Dict[str, Any]]) -> None:
        """处理来自数据源的数据"""
        for data in data_list:
            # 创建菜单条目
            entry_text = self._format_entry(data)
            
            # 计算优先级
            priority = self._calculate_priority(data)
            
            # 添加到条目数据
            entry_data = {
                'text': entry_text,
                'priority': priority,
                'data': data
            }
            
            # 添加到菜单条目
            self._menu_entries.append(entry_text)
            self._entry_data[len(self._menu_entries) - 1] = entry_data
        
        # 重新排序菜单条目
        self._sort_menu_entries()
        
        # 更新菜单
        self._terminal_menu.update_menu_entries(self._menu_entries)
    
    def _format_entry(self, data: Dict[str, Any]) -> str:
        """格式化菜单条目"""
        level = data.get('level', 'INFO')
        message = data.get('message', '')
        return f"[{level}] {message}"
    
    def _calculate_priority(self, data: Dict[str, Any]) -> float:
        """计算条目优先级"""
        level = data.get('level', 'INFO')
        timestamp = data.get('timestamp', time.time())
        
        # 基础优先级基于日志级别
        base_priority = self._priority_weights.get(level, 25)
        
        # 时间衰减因子 (最近的数据优先级更高)
        time_diff = time.time() - timestamp
        decay_factor = max(0.1, 1.0 - time_diff / 300.0)  # 5分钟后衰减到10%
        
        # 计算最终优先级
        priority = base_priority * decay_factor
        
        return priority
    
    def _sort_menu_entries(self) -> None:
        """根据优先级排序菜单条目"""
        # 分离锁定的条目和非锁定的条目
        locked_entries = []
        unlocked_entries = []
        
        for i, entry in enumerate(self._menu_entries):
            if i in self._locked_entries:
                locked_entries.append((i, self._entry_data[i]))
            else:
                unlocked_entries.append((i, self._entry_data[i]))
        
        # 对非锁定的条目按优先级排序
        unlocked_entries.sort(key=lambda x: x[1]['priority'], reverse=True)
        
        # 重新构建菜单条目列表
        new_menu_entries = []
        new_entry_data = {}
        new_locked_entries = set()
        
        # 保留锁定的条目在原来的位置
        for i, (old_index, entry_data) in enumerate(locked_entries):
            new_menu_entries.append(entry_data['text'])
            new_entry_data[i] = entry_data
            new_locked_entries.add(i)
        
        # 添加排序后的非锁定条目
        for i, (old_index, entry_data) in enumerate(unlocked_entries):
            new_menu_entries.append(entry_data['text'])
            new_entry_data[len(new_menu_entries) - 1] = entry_data
        
        # 更新内部状态
        self._menu_entries = new_menu_entries
        self._entry_data = new_entry_data
        self._locked_entries = new_locked_entries

def main():
    print("动态菜单系统示例")
    print("监控日志文件并根据优先级显示菜单")
    print("使用箭头键选择选项，按Enter确认，按q退出")
    print()
    
    # 创建终端菜单
    terminal_menu = TerminalMenu([])
    
    # 创建动态菜单系统
    dynamic_menu = DynamicMenuSystem(terminal_menu)
    
    # 创建日志文件数据源
    # 示例日志格式: [2023-10-01 12:00:00] ERROR: Something went wrong
    log_regex = r'\[(?P<timestamp>.*?)\] (?P<level>\w+): (?P<message>.*)'
    log_data_source = LogFileDataSource('test.log', log_regex)
    
    # 添加数据源
    dynamic_menu.add_data_source(log_data_source)
    
    # 启动数据源
    log_data_source.start()
    
    # 显示菜单
    menu_entry_index = terminal_menu.show(non_blocking=True, refresh_interval=0.5)
    if menu_entry_index is not None:
        print(f"你选择了: {terminal_menu._menu_entries[menu_entry_index]}")
    else:
        print("菜单已取消")
    
    # 停止数据源
    log_data_source.stop()

if __name__ == "__main__":
    main()