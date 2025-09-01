import re

def fix_svg_spacing(svg: str, spacing: int = 40) -> str:
    """
    Adjust spacing of <text y="..."> elements to prevent overlap.
    """
    updated_lines = []
    y_current = 0

    for line in svg.splitlines():
        if 'y="' in line:
            match = re.search(r'y="(\d+)"', line)
            if match:
                old_y = int(match.group(1))
                line = line.replace(f'y=\"{old_y}\"', f'y=\"{y_current}\"')
                y_current += spacing
        updated_lines.append(line)

    return "\n".join(updated_lines)
