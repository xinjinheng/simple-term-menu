#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
增强版分组菜单示例脚本

这个示例展示了simple-term-menu的分组功能的高级用法，包括：
- 分组的创建和显示
- 折叠/展开功能
- 分组预览功能
- 错误处理和边界情况
- 键盘快捷键
"""

import sys
import os

# 确保可以导入simple_term_menu模块
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# 安全导入
try:
    from simple_term_menu import TerminalMenu
except ImportError as e:
    print(f"错误：无法导入simple_term_menu模块: {e}")
    print("请确保simple_term_menu.py在当前目录中。")
    sys.exit(1)

def group_preview_function(group_name):
    """
    为分组提供预览信息的回调函数
    
    Args:
        group_name: 分组名称
    
    Returns:
        str: 预览文本
    """
    previews = {
        "系统设置": "系统配置和管理选项\n可自定义系统行为和偏好设置",
        "应用程序": "已安装的应用程序列表\n启动、管理和卸载应用",
        "文档": "文档和参考资料\n用户指南、教程和API文档",
        "开发工具": "编程和开发相关工具\n编辑器、编译器和调试器",
        "多媒体": "音频、视频和图像相关选项\n播放器和编辑工具",
        "网络": "网络配置和服务\n连接、共享和安全设置"
    }
    return previews.get(group_name, f"分组: {group_name}\n(没有可用的预览信息)")

def main():
    """
    主函数，创建和运行分组菜单示例
    """
    try:
        # 定义分组数据
        group_entries = [
            ("系统设置", ["显示设置", "声音设置", "网络设置", "用户账户", "隐私设置"]),
            ("应用程序", ["办公软件", "开发工具", "娱乐软件", "实用工具", "最近安装"]),
            ("文档", ["用户手册", "教程", "常见问题", "发行说明", "API参考"]),
            ("开发工具", ["代码编辑器", "版本控制", "调试工具", "构建系统", "测试框架"]),
            ("多媒体", ["音乐播放器", "视频播放器", "图像查看器", "媒体编辑器", "流媒体"]),
            ("网络", ["浏览器", "邮件客户端", "云存储", "远程访问", "网络诊断"])
        ]
        
        # 创建终端菜单
        terminal_menu = TerminalMenu(
            # 这里我们不提供menu_entries，而是使用group_entries
            # 菜单项将从group_entries中动态生成
            menu_entries=[],  # 占位符
            title="增强版分组菜单示例",
            # 启用分组功能
            group_entries=group_entries,
            # 分组标题样式
            group_title_style=["fg_green", "bold"],
            # 默认折叠状态
            default_group_collapsed=False,
            # 分组预览命令
            group_preview_command=group_preview_function,
            # 启用预览窗口
            preview_command=None,  # 普通项不使用预览
            preview_size=0.3,
            preview_title="分组信息",
            # 启用搜索功能
            show_search_hint=True,
            show_search_hint_text="按 '/' 搜索",
            # 启用状态栏
            status_bar="使用左右箭头折叠/展开分组 | 回车选择 | ESC退出",
            # 启用快捷键提示
            show_shortcut_hints=True
        )
        
        print("欢迎使用增强版分组菜单示例！")
        print("说明:")
        print("- 使用上下箭头导航菜单")
        print("- 选择分组标题后，使用左右箭头折叠/展开分组")
        print("- 按Enter键选择菜单项")
        print("- 按/键进行搜索")
        print("- 按ESC键退出")
        print("\n按Enter键继续...")
        input()
        
        # 显示菜单并处理选择
        while True:
            # 显示菜单并获取选择
            menu_entry_index = terminal_menu.show()
            
            # 处理选择结果
            if menu_entry_index is None:
                # 用户按ESC退出
                print("\n感谢使用！再见。")
                break
            
            # 获取选中的菜单项
            menu_entry = terminal_menu._menu_entries[menu_entry_index]
            
            # 检查是否选中了分组标题
            is_group_title = (hasattr(terminal_menu, '_is_group_title') and 
                            menu_entry_index < len(terminal_menu._is_group_title) and 
                            terminal_menu._is_group_title[menu_entry_index])
            
            if is_group_title:
                # 选中了分组标题，尝试获取分组索引
                try:
                    group_index = terminal_menu._is_group_title.index(True, menu_entry_index)
                    # 显示分组信息
                    print(f"\n您选择了分组: {menu_entry}")
                    print(f"当前状态: {'已折叠' if terminal_menu._group_collapsed[group_index] else '已展开'}")
                    print("提示: 使用左右箭头折叠/展开此分组")
                except (IndexError, ValueError):
                    print(f"\n您选择了分组: {menu_entry}")
                    print("提示: 使用左右箭头折叠/展开此分组")
            else:
                # 选中了普通菜单项
                print(f"\n您选择了: {menu_entry}")
                
                # 尝试获取其所属分组
                try:
                    if hasattr(terminal_menu, '_member_to_group') and menu_entry_index in terminal_menu._member_to_group:
                        group_index = terminal_menu._member_to_group[menu_entry_index]
                        if (hasattr(terminal_menu, '_menu_entries') and 
                            hasattr(terminal_menu, '_group_members') and 
                            group_index < len(terminal_menu._group_members)):
                            group_title_index = terminal_menu._group_members[group_index] - 1
                            if group_title_index >= 0 and group_title_index < len(terminal_menu._menu_entries):
                                group_title = terminal_menu._menu_entries[group_title_index]
                                print(f"所属分组: {group_title}")
                except Exception:
                    # 静默失败，不影响主要功能
                    pass
            
            print("\n按Enter键继续...")
            input()
            
    except KeyboardInterrupt:
        print("\n操作被用户中断。")
    except Exception as e:
        print(f"\n发生错误: {e}")
        import traceback
        traceback.print_exc()
    finally:
        print("\n程序已退出。")

if __name__ == "__main__":
    main()
