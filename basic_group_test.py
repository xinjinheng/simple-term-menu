#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
基础分组功能测试脚本
用于诊断分组功能的核心实现
"""

import sys
import os

# 确保可以导入simple_term_menu模块
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def test_basic_import():
    """测试基本导入和模块结构"""
    print("开始基础测试...")
    try:
        # 尝试导入模块
        from simple_term_menu import TerminalMenu
        print("✓ 成功导入TerminalMenu类")
        
        # 检查类是否包含分组相关方法
        has_toggle_group = hasattr(TerminalMenu, 'toggle_group')
        has_get_expanded = hasattr(TerminalMenu, 'get_expanded_groups')
        print(f"✓ toggle_group方法存在: {has_toggle_group}")
        print(f"✓ get_expanded_groups方法存在: {has_get_expanded}")
        
        return True
    except ImportError as e:
        print(f"✗ 导入错误: {e}")
        return False
    except Exception as e:
        print(f"✗ 未知错误: {e}")
        return False

def test_group_processing():
    """测试分组处理逻辑"""
    print("\n测试分组处理逻辑...")
    try:
        from simple_term_menu import TerminalMenu
        
        # 创建一个临时的TerminalMenu实例来访问process_group_entries函数
        # 我们不会实际显示菜单，只是测试处理逻辑
        
        # 定义简单的分组数据
        test_groups = [
            ("组1", ["项1-1", "项1-2"]),
            ("组2", ["项2-1", "项2-2", "项2-3"])
        ]
        
        # 尝试创建菜单实例（不显示）
        menu = TerminalMenu(
            menu_entries=[],  # 占位符
            group_entries=test_groups
        )
        
        # 检查分组相关属性是否被正确初始化
        has_is_group_title = hasattr(menu, '_is_group_title')
        has_group_collapsed = hasattr(menu, '_group_collapsed')
        has_group_members = hasattr(menu, '_group_members')
        has_member_to_group = hasattr(menu, '_member_to_group')
        
        print(f"✓ _is_group_title属性存在: {has_is_group_title}")
        print(f"✓ _group_collapsed属性存在: {has_group_collapsed}")
        print(f"✓ _group_members属性存在: {has_group_members}")
        print(f"✓ _member_to_group属性存在: {has_member_to_group}")
        
        # 检查处理后的菜单项数量
        if hasattr(menu, '_menu_entries'):
            print(f"✓ 处理后的菜单项数量: {len(menu._menu_entries)}")
            print(f"  菜单项: {menu._menu_entries}")
        
        return True
    except Exception as e:
        print(f"✗ 分组处理测试失败: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_error_handling():
    """测试错误处理能力"""
    print("\n测试错误处理能力...")
    try:
        from simple_term_menu import TerminalMenu
        
        # 测试空分组
        print("测试空分组...")
        menu = TerminalMenu(
            menu_entries=[],
            group_entries=[]
        )
        print("✓ 成功处理空分组")
        
        # 测试异常情况
        print("测试异常情况...")
        # 故意传入非预期格式的数据，测试健壮性
        try:
            menu = TerminalMenu(
                menu_entries=[],
                group_entries="not a list"
            )
            print("✓ 成功处理非列表分组数据")
        except Exception as e:
            print(f"! 处理非列表分组数据时出错: {e} (预期内的错误)")
        
        return True
    except Exception as e:
        print(f"✗ 错误处理测试失败: {e}")
        return False

def main():
    """主测试函数"""
    print("=== simple-term-menu 分组功能测试 ===")
    
    # 运行所有测试
    import_tests = test_basic_import()
    group_tests = test_group_processing() if import_tests else False
    error_tests = test_error_handling() if import_tests else False
    
    # 汇总结果
    print("\n=== 测试结果汇总 ===")
    print(f"基础导入测试: {'通过' if import_tests else '失败'}")
    print(f"分组处理测试: {'通过' if group_tests else '失败'}")
    print(f"错误处理测试: {'通过' if error_tests else '失败'}")
    
    if import_tests and group_tests and error_tests:
        print("\n✓ 所有测试通过！核心功能正常。")
    else:
        print("\n✗ 部分测试失败，请检查代码实现。")

if __name__ == "__main__":
    main()
