#!/usr/bin/env python3
"""
示例脚本：演示simple-term-menu的分组与折叠功能
"""

from simple_term_menu import TerminalMenu

def group_preview_function(group_title):
    """为分组标题提供预览内容的回调函数"""
    preview_map = {
        "[g] 系统设置": "系统设置组包含各种系统级别的配置选项，如显示设置、声音设置和网络配置等。",
        "[a] 应用程序": "应用程序组包含已安装的应用程序列表，可快速启动或管理应用。",
        "[d] 文档": "文档组包含常用文档和文件夹，方便快速访问重要文件。"
    }
    return preview_map.get(group_title, f"这是 '{group_title}' 分组的预览内容")

def main():
    # 定义分组结构
    group_entries = [
        ("[g] 系统设置", ["显示设置", "声音设置", "网络配置", "用户账户", "电源选项"]),
        ("[a] 应用程序", ["浏览器", "文本编辑器", "终端模拟器", "文件管理器"]),
        ("[d] 文档", ["项目报告", "会议记录", "设计文档", "用户手册"])
    ]
    
    # 创建带分组功能的菜单
    terminal_menu = TerminalMenu(
        group_entries=group_entries,
        title="分组菜单示例",
        group_title_style=("fg_green", "bold"),
        default_group_collapsed=False,
        group_preview_command=group_preview_function,
        preview_title="分组预览",
        preview_size=0.25,
        preview_border=True,
        search_key="/",
        show_shortcut_hints=True,
        show_shortcut_hints_in_status_bar=True,
        status_bar_below_preview=True
    )
    
    print("=== 分组菜单功能演示 ===")
    print("使用上下箭头键导航菜单")
    print("选中分组标题后按Enter可切换展开/折叠状态")
    print("使用Ctrl+Shift+E展开所有分组")
    print("使用Ctrl+Shift+C折叠所有分组")
    print("使用/键进入搜索模式，可搜索分组标题和条目")
    print("使用g、a、d等快捷键快速跳转到对应分组")
    print("\n按Enter开始演示...")
    input()
    
    # 显示菜单
    menu_entry_index = terminal_menu.show()
    
    if menu_entry_index is not None:
        selected_entry = terminal_menu.chosen_menu_entry
        print(f"\n选中的条目: {selected_entry}")
        print(f"选中的索引: {menu_entry_index}")
        print(f"展开的分组: {terminal_menu.get_expanded_groups()}")
    else:
        print("\n未选择任何条目")

if __name__ == "__main__":
    try:
        main()
    except ImportError:
        print("错误：无法导入simple_term_menu模块。请确保模块在Python路径中。")
    except Exception as e:
        print(f"发生错误：{type(e).__name__}: {e}")
        import traceback
        traceback.print_exc()
