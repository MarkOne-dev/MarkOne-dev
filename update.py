import re
from pathlib import Path
from html import escape

# File Paths
ASCII_INPUT = "assets/ascii-art.txt"
SVG_FILES = ["dark.svg", "light.svg"]

# ASCII Placement inside SVG
START_X = 30
START_Y = 79.98
LINE_HEIGHT = 7.545

# 1. Read and Process ASCII Art
if not Path(ASCII_INPUT).exists():
    print(f"Error: {ASCII_INPUT} does not exist.")
    exit(1)

raw_ascii = Path(ASCII_INPUT).read_text(encoding="utf-8")
lines = raw_ascii.splitlines()

# Rstrip to remove trailing spaces (keeping leading spacing)
lines = [line.rstrip() for line in lines]

# Build the tspan strings
tspan_lines = []
y = START_Y
for line in lines:
    escaped_line = escape(line)
    tspan_lines.append(
        f'<tspan x="{START_X}" y="{y:.2f}" xml:space="preserve">{escaped_line}</tspan>'
    )
    y += LINE_HEIGHT

ascii_block = "\n".join(tspan_lines)

# 2. Setup Information Replacement Rules
info_updates = {
    # Terminal title bar and Head labels
    r'(sushmita|aldo)@devos ~ % ./profile.sh --live': r'aldo@devos ~ % ./profile.sh --live',
    r'class="head">(sushmita|aldo)@devos</tspan>': r'class="head">aldo@devos</tspan>',
    
    # Shift SCANNING indicator to the left to prevent overflow/clipping
    r'<circle cx="1122" cy="20" r="4" fill="(.*?)">': r'<circle cx="1092" cy="20" r="4" fill="\1">',
    r'<text x="1132" y="24" class="scan-label">SCANNING</text>': r'<text x="1102" y="24" class="scan-label">SCANNING</text>',
    
    # Simple keys (Aligned at Column 26)
    r'class="key">Subject</tspan><tspan class="cc">.*?<\/tspan><tspan class="value">.*?<\/tspan>': r'class="key">Subject</tspan><tspan class="cc">: ............. </tspan><tspan class="value">Aldo Jeanfranco Machacca Soto</tspan>',
    r'class="key">Role</tspan><tspan class="cc">.*?<\/tspan><tspan class="value">.*?<\/tspan>': r'class="key">Role</tspan><tspan class="cc">: ................ </tspan><tspan class="value">Backend Developer</tspan>',
    r'class="key">Origin</tspan><tspan class="cc">.*?<\/tspan><tspan class="value">.*?<\/tspan>': r'class="key">Origin</tspan><tspan class="cc">: .............. </tspan><tspan class="value">Lima, Perú</tspan>',
    r'class="key">Education</tspan><tspan class="cc">.*?<\/tspan><tspan class="value">.*?<\/tspan>': r'class="key">Education</tspan><tspan class="cc">: ........... </tspan><tspan class="value">Software Engineering Student (UPC)</tspan>',
    r'class="key">Status</tspan><tspan class="cc">.*?<\/tspan><tspan class="value">.*?<\/tspan>': r'class="key">Status</tspan><tspan class="cc">: .............. </tspan><tspan class="value">Learning</tspan>',
    r'class="key">ToolChain</tspan><tspan class="cc">.*?<\/tspan><tspan class="value">.*?<\/tspan>': r'class="key">ToolChain</tspan><tspan class="cc">: ........... </tspan><tspan class="value">VS Code, Git, Docker, IntelliJ IDEA, Rider</tspan>',
    
    # Nested/Dotted keys (Aligned at Column 26)
    r'class="key">Core</tspan><tspan class="cc">.</tspan><tspan class="key">Lang</tspan><tspan class="cc">.*?<\/tspan><tspan class="value">.*?<\/tspan>': r'class="key">Core</tspan><tspan class="cc">.</tspan><tspan class="key">Lang</tspan><tspan class="cc">: ........... </tspan><tspan class="value">Java, TypeScript, JavaScript, Python, C++</tspan>',
    r'class="key">Core</tspan><tspan class="cc">.</tspan><tspan class="key">Frontend</tspan><tspan class="cc">.*?<\/tspan><tspan class="value">.*?<\/tspan>': r'class="key">Core</tspan><tspan class="cc">.</tspan><tspan class="key">Frontend</tspan><tspan class="cc">: ....... </tspan><tspan class="value">Angular, Vue, HTML, CSS</tspan>',
    r'class="key">Core</tspan><tspan class="cc">.</tspan><tspan class="key">Backend</tspan><tspan class="cc">.*?<\/tspan><tspan class="value">.*?<\/tspan>': r'class="key">Core</tspan><tspan class="cc">.</tspan><tspan class="key">Backend</tspan><tspan class="cc">: ........ </tspan><tspan class="value">Node.js, Spring Boot, .NET</tspan>',
    r'class="key">Core</tspan><tspan class="cc">.</tspan><tspan class="key">Database</tspan><tspan class="cc">.*?<\/tspan><tspan class="value">.*?<\/tspan>': r'class="key">Core</tspan><tspan class="cc">.</tspan><tspan class="key">Database</tspan><tspan class="cc">: ....... </tspan><tspan class="value">PostgreSQL, MySQL, SQL Server, MongoDB</tspan>',
    r'class="key">Core</tspan><tspan class="cc">.</tspan><tspan class="key">Infra</tspan><tspan class="cc">.*?<\/tspan><tspan class="value">.*?<\/tspan>': r'class="key">Core</tspan><tspan class="cc">.</tspan><tspan class="key">Infra</tspan><tspan class="cc">: .......... </tspan><tspan class="value">-</tspan>',
    
    # Contact Info (Aligned at Column 26)
    r'class="key">Grid</tspan><tspan class="cc">.</tspan><tspan class="key">Mail</tspan><tspan class="cc">.*?<\/tspan><tspan class="value">.*?<\/tspan>': r'class="key">Grid</tspan><tspan class="cc">.</tspan><tspan class="key">Mail</tspan><tspan class="cc">: ........... </tspan><tspan class="value">correo@ejemplo.com</tspan>',
    r'class="key">Grid</tspan><tspan class="cc">.</tspan><tspan class="key">Portfolio</tspan><tspan class="cc">.*?<\/tspan><tspan class="value">.*?<\/tspan>': r'class="key">Grid</tspan><tspan class="cc">.</tspan><tspan class="key">Portfolio</tspan><tspan class="cc">: ...... </tspan><tspan class="value">portafolio.com</tspan>',
    r'class="key">Grid</tspan><tspan class="cc">.</tspan><tspan class="key">LinkedIn</tspan><tspan class="cc">.*?<\/tspan><tspan class="value">.*?<\/tspan>': r'class="key">Grid</tspan><tspan class="cc">.</tspan><tspan class="key">LinkedIn</tspan><tspan class="cc">: ....... </tspan><tspan class="value">linkedin.com/in/usuario</tspan>',
    r'class="key">Grid</tspan><tspan class="cc">.</tspan><tspan class="key">Github</tspan><tspan class="cc">.*?<\/tspan><tspan class="value">.*?<\/tspan>': r'class="key">Grid</tspan><tspan class="cc">.</tspan><tspan class="key">Github</tspan><tspan class="cc">: ......... </tspan><tspan class="value">github.com/MarkOne-dev</tspan>',
}

start_marker = '<text x="30" y="0" class="ascii">'
end_marker = '</text>'

# 3. Update each SVG file
for svg_name in SVG_FILES:
    svg_path = Path(svg_name)
    if not svg_path.exists():
        print(f"Warning: {svg_name} not found, skipping.")
        continue
    
    print(f"Updating {svg_name}...")
    content = svg_path.read_text(encoding="utf-8")
    
    # A. Replace ASCII art block
    start_idx = content.find(start_marker)
    if start_idx == -1:
        print(f"Error: Could not find start marker in {svg_name}. Skipping ASCII insertion.")
        continue
    
    end_idx = content.find(end_marker, start_idx)
    if end_idx == -1:
        print(f"Error: Could not find end marker in {svg_name}. Skipping ASCII insertion.")
        continue
    
    # Replace content between markers
    content = (
        content[:start_idx + len(start_marker)] +
        "\n  " +
        ascii_block +
        "\n  " +
        content[end_idx:]
    )
    
    # B. Replace System Info values
    for pattern, replacement in info_updates.items():
        content, count = re.subn(pattern, replacement, content)
        if count == 0:
            print(f"  Note: Pattern '{pattern}' not matched.")
            
    svg_path.write_text(content, encoding="utf-8")
    print(f"Successfully updated {svg_name}!")
