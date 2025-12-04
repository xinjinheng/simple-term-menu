import simple_term_menu

# 创建一个简单的菜单
menu = simple_term_menu.TerminalMenu(
    ['Option 1', 'Option 2', 'Option 3'],
    preview_command='echo {}',
    preview_max_output_size=1024,
    preview_timeout=2.0,
    log_level='DEBUG',
    log_file='test.log'
)

print('Menu created successfully!')
print('Preview max output size:', menu.preview_max_output_size)
print('Preview timeout:', menu.preview_timeout)
print('Log level:', menu.log_level)
print('Log file:', menu.log_file)
