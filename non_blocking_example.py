#!/usr/bin/env python3

import time
import threading
from simple_term_menu import TerminalMenu

def main():
    print("非阻塞动态菜单刷新示例")
    print("菜单将每隔1秒自动更新一次")
    print("使用箭头键选择选项，按Enter确认，按q退出")
    print()
    
    # 初始菜单选项
    options = ["选项 1", "选项 2", "选项 3"]
    terminal_menu = TerminalMenu(options)
    
    # 定义一个函数来更新菜单条目
    def update_menu():
        count = 4
        while True:
            time.sleep(1)
            # 创建新的菜单条目
            new_options = [f"选项 {i}" for i in range(1, count)]
            new_options.append(f"新增选项 {count}")
            count += 1
            # 更新菜单
            terminal_menu.update_menu_entries(new_options)
    
    # 启动更新线程
    update_thread = threading.Thread(target=update_menu, daemon=True)
    update_thread.start()
    
    # 使用非阻塞模式显示菜单
    menu_entry_index = terminal_menu.show(non_blocking=True, refresh_interval=0.5)
    if menu_entry_index is not None:
        print(f"你选择了: {terminal_menu._menu_entries[menu_entry_index]}")
    else:
        print("菜单已取消")

if __name__ == "__main__":
    main()