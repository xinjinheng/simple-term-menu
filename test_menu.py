import simple_term_menu

print('Import successful!')

# Create a menu with default parameters
menu = simple_term_menu.TerminalMenu(['Option 1', 'Option 2'])
print('Menu created successfully!')

# Print the new parameters
print(f'Preview max output size: {menu.preview_max_output_size}')
print(f'Preview timeout: {menu.preview_timeout}')
print(f'Log level: {menu.log_level}')
print(f'Log file: {menu.log_file}')

# Create a menu with custom parameters
menu2 = simple_term_menu.TerminalMenu(
    ['Option A', 'Option B'],
    preview_max_output_size=1024,
    preview_timeout=5.0,
    log_level='DEBUG',
    log_file='menu.log'
)
print('Menu with custom parameters created successfully!')

# Print the custom parameters
print(f'Custom preview max output size: {menu2.preview_max_output_size}')
print(f'Custom preview timeout: {menu2.preview_timeout}')
print(f'Custom log level: {menu2.log_level}')
print(f'Custom log file: {menu2.log_file}')

print('All tests passed!')