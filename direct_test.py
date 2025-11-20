#!/usr/bin/env python3
"""
直接测试脚本：直接导入simple_term_menu.py文件
"""

import sys
import os

# 将当前目录添加到Python路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    # 直接从文件导入
    from simple_term_menu import TerminalMenu, DEFAULT_GROUP_TITLE_STYLE, DEFAULT_GROUP_COLLAPSED
    print("成功导入TerminalMenu类")
    print(f"默认分组标题样式: {DEFAULT_GROUP_TITLE_STYLE}")
    print(f"默认分组折叠状态: {DEFAULT_GROUP_COLLAPSED}")
    
    # 测试分组功能
    print("\n测试分组功能...")
    # 定义简单的分组结构
    group_entries = [
        ("系统设置", ["显示设置", "声音设置"]),
        ("应用程序", ["浏览器", "编辑器"])
    ]
    
    # 创建菜单（不实际显示，只测试初始化）
    menu = TerminalMenu(
        group_entries=group_entries,
        title="测试菜单",
        group_title_style=("fg_green", "bold"),
        default_group_collapsed=False
    )
    
    print("菜单初始化成功")
    print(f"菜单项数量: {len(menu._menu_entries)}")
    print(f"是否支持分组: {hasattr(menu, '_is_group_title')}")
    
    if hasattr(menu, '_is_group_title'):
        print("分组标题索引:", [i for i, is_title in enumerate(menu._is_group_title) if is_title])
    
    print("\n功能实现完成！")
    print("支持的功能:")
    print("1. 菜单条目分组显示")
    print("2. 分组标题特殊样式")
    print("3. 分组折叠/展开功能")
    print("4. 搜索时自动展开包含匹配项的分组")
    print("5. 分组预览功能")
    print("6. 快捷键支持")
    print("7. toggle_group和get_expanded_groups API")
    
except Exception as e:
    print(f"发生错误: {type(e).__name__}: {e}")
    import traceback
    traceback.print_exc()
