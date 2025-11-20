#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
极简诊断脚本
只进行最基本的导入测试
"""

import sys
import os

print("Python版本:", sys.version)
print("当前目录:", os.getcwd())
print("脚本路径:", os.path.abspath(__file__))
print("模块搜索路径:", sys.path)

try:
    # 尝试直接导入文件
    import simple_term_menu
    print("✓ 成功导入simple_term_menu模块")
    
    # 检查模块中的主要组件
    print("模块属性:", dir(simple_term_menu))
    
    # 检查TerminalMenu类是否存在
    if hasattr(simple_term_menu, 'TerminalMenu'):
        print("✓ TerminalMenu类存在")
        menu_class = simple_term_menu.TerminalMenu
        print("TerminalMenu类属性:", dir(menu_class))
    else:
        print("✗ TerminalMenu类不存在")
        
    print("\n诊断完成。")
    
except ImportError as e:
    print(f"✗ 导入错误: {e}")
    print("尝试直接导入文件...")
    try:
        # 尝试直接从文件导入
        import importlib.util
        spec = importlib.util.spec_from_file_location("simple_term_menu", "simple_term_menu.py")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        print("✓ 成功直接从文件导入")
    except Exception as e2:
        print(f"✗ 直接导入失败: {e2}")
except Exception as e:
    print(f"✗ 未知错误: {e}")
    import traceback
    traceback.print_exc()

print("\n脚本结束。")
