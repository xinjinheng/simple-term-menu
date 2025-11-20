#!/usr/bin/env python3
"""
简单测试脚本：检查simple_term_menu模块的导入情况
"""

import sys
print(f"Python版本: {sys.version}")
print(f"当前目录: {__file__}")

try:
    # 尝试直接导入simple_term_menu
    import simple_term_menu
    print(f"成功导入simple_term_menu模块，版本: {getattr(simple_term_menu, '__version__', '未知')}")
    
    # 检查模块中的TerminalMenu类
    if hasattr(simple_term_menu, 'TerminalMenu'):
        print("TerminalMenu类存在")
        # 检查是否包含我们添加的分组相关参数
        import inspect
        sig = inspect.signature(simple_term_menu.TerminalMenu.__init__)
        print(f"__init__方法参数: {list(sig.parameters.keys())}")
        
        # 检查是否包含我们添加的新方法
        methods = dir(simple_term_menu.TerminalMenu)
        print(f"包含toggle_group方法: {'toggle_group' in methods}")
        print(f"包含get_expanded_groups方法: {'get_expanded_groups' in methods}")
    else:
        print("TerminalMenu类不存在")
        
except ImportError as e:
    print(f"导入错误: {e}")
    import traceback
    traceback.print_exc()

except Exception as e:
    print(f"发生其他错误: {type(e).__name__}: {e}")
    import traceback
    traceback.print_exc()
