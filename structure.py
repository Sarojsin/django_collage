import os

ignore_dirs = {
    '.git', '.venv', '__pycache__', '.pytest_cache', '.idea', '.vscode', 'node_modules', 'site-packages', 'venv', 'env'
}

emoji_map = {
    'app': '📱',
    'core': '🎯',
    'middleware': '🔐',
    'web': '🌐',
    'api': '🔌',
    'static': '📁',
    'models': '🗄️',
    'routes': '🔀',
    'repositories': '💼',
    'services': '🎯',
    'tables': '📋',
    'templates': '🎨',
    'tests': '🧪',
    'utils': '🔧',
    'scripts': '🛠️',
    'database': '🗂️',
    'config': '🔧',
    'media': '📊',
    'migrations': '🗃️'
}

def get_emoji(name):
    return emoji_map.get(name, '')

def generate_tree(startpath):
    output = []
    output.append("school_management_system/")
    
    for root, dirs, files in os.walk(startpath):
        dirs[:] = [d for d in dirs if d not in ignore_dirs]
        
        level = root.replace(startpath, '').count(os.sep)
        indent = '│   ' * (level)
        subindent = '│   ' * (level + 1)
        
        if root != startpath:
             dirname = os.path.basename(root)
             emoji = get_emoji(dirname)
             display_name = f"{emoji} {dirname}/" if emoji else f"{dirname}/"
             # Use a branching character
             output.append(f"{indent[:-4]}├── {display_name}")
        
        # Limit depth to avoid too much noise, or just let it run? 
        # The project seems to have deep nesting in templates/static.
        # Let's try to match the style of displaying files.
        
        # Sort files and dirs
        files.sort()
        dirs.sort()

        for f in files:
            output.append(f"{subindent}├── {f}")
            
    return "\n".join(output)

# Since os.walk is generating a flat list of visits, the indentation logic above is slightly flawed for a strict tree view.
# A recursive function is better for drawing the tree lines correctly.

def print_tree(dir_path, prefix=''):
    items = os.listdir(dir_path)
    items = [i for i in items if i not in ignore_dirs]
    items.sort()
    
    # Separate directories and files
    dirs = [i for i in items if os.path.isdir(os.path.join(dir_path, i))]
    files = [i for i in items if os.path.isfile(os.path.join(dir_path, i))]
    
    # Process all items (dirs first then files, or mixed? mixed is standard alphabetical, but folders first often looks better in structure docs. The user's doc mixes them or folders first? 
    # The user's doc has folders like 📱 app/ then lists files in root.
    # Let's put folders first then files.
    
    entries = dirs + files
    
    for index, item in enumerate(entries):
        path = os.path.join(dir_path, item)
        is_last = (index == len(entries) - 1)
        
        connector = '└── ' if is_last else '├── '
        
        emoji = ''
        if os.path.isdir(path):
            emoji = get_emoji(item)
            display_name = f"{emoji} {item}/" if emoji else f"{item}/"
        else:
            display_name = item
            
        print(f"{prefix}{connector}{display_name}")
        
        if os.path.isdir(path):
            extension = '    ' if is_last else '│   '
            print_tree(path, prefix + extension)

if __name__ == "__main__":
    import sys
    
    # Add excludes
    ignore_files = {'generate_tree.py', 'tree.txt', 'fail_output.txt', 'test_output.txt', 'test_output_2.txt', 'server.log', '.DS_Store'}
    
    with open('tree.txt', 'w', encoding='utf-8') as f:
        def custom_print(s):
            f.write(s + '\n')
            
        custom_print("school_management_system/")
        
        # Redefine print_tree to use custom_print and filter files
        def print_tree_to_file(dir_path, prefix=''):
            try:
                items = os.listdir(dir_path)
            except PermissionError:
                return
                
            items = [i for i in items if i not in ignore_dirs and i not in ignore_files and not i.endswith('.pyc')]
            items.sort()
            
            dirs = [i for i in items if os.path.isdir(os.path.join(dir_path, i))]
            files = [i for i in items if os.path.isfile(os.path.join(dir_path, i))]
            
            entries = dirs + files
            
            for index, item in enumerate(entries):
                path = os.path.join(dir_path, item)
                is_last = (index == len(entries) - 1)
                
                connector = '└── ' if is_last else '├── '
                
                emoji = ''
                if os.path.isdir(path):
                    emoji = get_emoji(item)
                    display_name = f"{emoji} {item}/" if emoji else f"{item}/"
                else:
                    display_name = item
                    
                custom_print(f"{prefix}{connector}{display_name}")
                
                if os.path.isdir(path):
                    extension = '    ' if is_last else '│   '
                    print_tree_to_file(path, prefix + extension)

        print_tree_to_file('.')
