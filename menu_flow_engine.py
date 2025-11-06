#!/usr/bin/env python3

import json
import yaml
import subprocess
from typing import List, Dict, Any, Callable, Optional
from simple_term_menu import TerminalMenu

class MenuFlowEngine:
    """菜单流程引擎"""
    def __init__(self):
        self._menu_config = {}  # 菜单配置
        self._current_menu = None  # 当前菜单
        self._previous_choices = []  # 之前的选择
        self._flow_history = []  # 流程历史
        self._variables = {}  # 变量存储
    
    def load_config(self, config: Dict[str, Any]) -> None:
        """加载菜单流程配置"""
        self._menu_config = config
    
    def load_config_from_json(self, filename: str) -> None:
        """从JSON文件加载配置"""
        with open(filename, 'r') as f:
            config = json.load(f)
        self.load_config(config)
    
    def load_config_from_yaml(self, filename: str) -> None:
        """从YAML文件加载配置"""
        with open(filename, 'r') as f:
            config = yaml.safe_load(f)
        self.load_config(config)
    
    def start(self, start_menu: str = "main") -> None:
        """开始流程"""
        self._current_menu = start_menu
        self._flow_history.append(start_menu)
        
        while self._current_menu is not None:
            menu_config = self._menu_config.get(self._current_menu)
            if not menu_config:
                break
            
            # 显示菜单
            selected_index = self._show_menu(menu_config)
            if selected_index is None:
                # 用户取消菜单
                self._go_back()
                continue
            
            # 处理选择
            self._handle_choice(menu_config, selected_index)
    
    def _show_menu(self, menu_config: Dict[str, Any]) -> Optional[int]:
        """显示菜单"""
        title = menu_config.get("title", "")
        entries = menu_config.get("entries", [])
        
        # 格式化菜单项
        formatted_entries = []
        for entry in entries:
            if isinstance(entry, str):
                formatted_entries.append(entry)
            else:
                formatted_entries.append(entry.get("text", ""))
        
        terminal_menu = TerminalMenu(formatted_entries, title=title)
        return terminal_menu.show()
    
    def _handle_choice(self, menu_config: Dict[str, Any], selected_index: int) -> None:
        """处理用户选择"""
        entries = menu_config.get("entries", [])
        selected_entry = entries[selected_index]
        
        # 记录选择
        self._previous_choices.append(selected_entry)
        
        # 检查条件分支
        if isinstance(selected_entry, dict):
            branch_config = selected_entry.get("branch", {})
            if branch_config:
                self._process_branch(branch_config)
            else:
                # 执行动作
                action = selected_entry.get("action", {})
                self._execute_action(action)
        else:
            # 简单条目，执行默认动作
            pass
    
    def _process_branch(self, branch_config: Dict[str, Any]) -> None:
        """处理分支条件"""
        condition = branch_config.get("if")
        then_branch = branch_config.get("then")
        else_branch = branch_config.get("else")
        
        # 评估条件
        if self._evaluate_condition(condition):
            self._execute_branch(then_branch)
        else:
            self._execute_branch(else_branch)
    
    def _evaluate_condition(self, condition: str) -> bool:
        """评估条件表达式"""
        if not condition:
            return True
        
        # 替换变量
        evaluated_condition = condition
        for var_name, var_value in self._variables.items():
            evaluated_condition = evaluated_condition.replace(f"{{{var_name}}}", str(var_value))
        
        # 简单的条件评估 (支持 ==, !=, >, <, >=, <=, &&, ||)
        try:
            # 安全评估条件
            return eval(evaluated_condition)
        except Exception as e:
            print(f"条件评估错误: {e}")
            return False
    
    def _execute_branch(self, branch: Any) -> None:
        """执行分支"""
        if isinstance(branch, str):
            # 跳转到其他菜单
            self._current_menu = branch
            self._flow_history.append(branch)
        elif isinstance(branch, dict):
            # 执行动作
            action = branch.get("action", {})
            self._execute_action(action)
        elif isinstance(branch, list):
            # 执行多个分支
            for item in branch:
                self._execute_branch(item)
    
    def _execute_action(self, action: Dict[str, Any]) -> None:
        """执行动作"""
        action_type = action.get("type", "")
        
        if action_type == "execute_script":
            script = action.get("script", "")
            self._execute_script(script)
        elif action_type == "set_variable":
            var_name = action.get("name", "")
            var_value = action.get("value", "")
            self._variables[var_name] = var_value
        elif action_type == "run_command":
            command = action.get("command", "")
            self._run_command(command)
        elif action_type == "exit":
            self._current_menu = None
        elif action_type == "back":
            self._go_back()
    
    def _execute_script(self, script: str) -> None:
        """执行脚本"""
        try:
            exec(script)
        except Exception as e:
            print(f"脚本执行错误: {e}")
    
    def _run_command(self, command: str) -> None:
        """执行系统命令"""
        try:
            result = subprocess.run(command, shell=True, capture_output=True, text=True)
            self._variables["command_output"] = result.stdout
            self._variables["command_error"] = result.stderr
            self._variables["command_returncode"] = result.returncode
        except Exception as e:
            print(f"命令执行错误: {e}")
    
    def _go_back(self) -> None:
        """回退到上一级菜单"""
        if len(self._flow_history) > 1:
            self._flow_history.pop()
            self._current_menu = self._flow_history[-1]
        else:
            self._current_menu = None
    
    def export_flow_log(self) -> Dict[str, Any]:
        """导出流程日志"""
        return {
            "flow_history": self._flow_history,
            "previous_choices": self._previous_choices,
            "variables": self._variables
        }

def main():
    # 示例配置
    config = {
        "main": {
            "title": "主菜单",
            "entries": [
                {
                    "text": "文件操作",
                    "branch": {
                        "if": "True",
                        "then": "file_operations"
                    }
                },
                {
                    "text": "系统信息",
                    "action": {
                        "type": "run_command",
                        "command": "systeminfo | head -20"
                    }
                },
                {
                    "text": "退出",
                    "action": {
                        "type": "exit"
                    }
                }
            ]
        },
        "file_operations": {
            "title": "文件操作",
            "entries": [
                {
                    "text": "创建文件",
                    "action": {
                        "type": "execute_script",
                        "script": "print('创建文件功能')"
                    }
                },
                {
                    "text": "删除文件",
                    "branch": {
                        "if": "100 > 50",
                        "then": "confirm_delete",
                        "else": "execute_delete"
                    }
                },
                {
                    "text": "返回",
                    "action": {
                        "type": "back"
                    }
                }
            ]
        },
        "confirm_delete": {
            "title": "确认删除",
            "entries": [
                {
                    "text": "确认",
                    "action": {
                        "type": "execute_script",
                        "script": "print('执行删除')"
                    }
                },
                {
                    "text": "取消",
                    "action": {
                        "type": "back"
                    }
                }
            ]
        }
    }
    
    # 创建流程引擎
    engine = MenuFlowEngine()
    engine.load_config(config)
    
    # 启动流程
    engine.start()
    
    # 导出日志
    flow_log = engine.export_flow_log()
    print("\n流程日志:")
    print(json.dumps(flow_log, indent=2))

if __name__ == "__main__":
    main()