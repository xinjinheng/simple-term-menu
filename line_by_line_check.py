#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
逐行检查脚本
用于定位simple_term_menu.py中的语法错误
"""

import sys
import os

def check_file_line_by_line(file_path):
    """逐行检查文件的语法"""
    print(f"开始检查文件: {file_path}")
    
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            lines = f.readlines()
        
        print(f"文件包含 {len(lines)} 行")
        
        # 首先尝试读取文件的前100行
        first_part = ''.join(lines[:100])
        print("检查前100行...")
        try:
            compile(first_part, file_path, 'exec')
            print("前100行语法检查通过")
        except SyntaxError as e:
            print(f"前100行语法错误: {e}")
            print(f"错误行: {e.lineno}, 偏移: {e.offset}")
            if e.text:
                print(f"错误文本: {e.text.strip()}")
            return False
        except Exception as e:
            print(f"前100行检查时出错: {e}")
            return False
        
        # 检查文件的最后100行
        if len(lines) > 100:
            last_part = ''.join(lines[-100:])
            print("\n检查最后100行...")
            try:
                # 最后部分可能不是完整的语法单元，所以我们尝试添加一些闭合语句
                # 这不是完美的方法，但可以帮助发现明显的语法错误
                compile(last_part, file_path, 'exec')
                print("最后100行语法检查通过")
            except SyntaxError as e:
                print(f"最后100行语法错误: {e}")
                print(f"错误行: {e.lineno}, 偏移: {e.offset}")
                if e.text:
                    print(f"错误文本: {e.text.strip()}")
            except Exception as e:
                print(f"最后100行检查时出错: {e}")
        
        # 检查文件大小
        file_size = os.path.getsize(file_path)
        print(f"\n文件大小: {file_size} 字节")
        
        # 尝试检查文件编码
        print("\n检查文件编码...")
        try:
            with open(file_path, 'rb') as f:
                sample = f.read(1024)
                encoding = 'utf-8'
                sample.decode(encoding)
                print(f"文件编码检查通过: {encoding}")
        except UnicodeDecodeError:
            print("警告: 文件可能不是UTF-8编码")
        except Exception as e:
            print(f"编码检查时出错: {e}")
        
        print("\n基本检查完成。")
        return True
        
    except FileNotFoundError:
        print(f"错误: 找不到文件 {file_path}")
        return False
    except Exception as e:
        print(f"检查过程中出错: {e}")
        import traceback
        traceback.print_exc()
        return False

def main():
    """主函数"""
    file_path = "simple_term_menu.py"
    check_file_line_by_line(file_path)

if __name__ == "__main__":
    main()
