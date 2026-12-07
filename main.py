import matplotlib.font_manager as fm
from matplotlib.textpath import TextPath
from matplotlib.font_manager import FontProperties

# Find a bold sans-serif font installed in the system to convert text to pure vector <path>
font_path = fm.findfont(FontProperties(family='DejaVu Sans', weight='bold'))
mono_path = fm.findfont(FontProperties(family='DejaVu Sans Mono', weight='bold'))

def text_to_svg_path(text, size, x_center, y_baseline, font_file=font_path, letter_spacing=0):
    fp = FontProperties(fname=font_file, size=size)
    # Build character by character if letter_spacing > 0
    chars = list(text)
    paths = []
    widths = []
    for ch in chars:
        if ch == ' ':
            widths.append(size * 0.35)
            paths.append(None)
        else:
            tp = TextPath((0, 0), ch, prop=fp)
            bbox = tp.get_extents()
            widths.append(bbox.width)
            paths.append((tp, bbox.xmin))
    total_w = sum(widths) + letter_spacing * max(0, len(chars) - 1)
    curr_x = x_center - total_w / 2.0
    d_list = []
    for i, item in enumerate(paths):
        if item is not None:
            tp, xmin = item
            # Matplotlib Y goes up, SVG Y goes down -> flip Y
            verts = tp.vertices
            codes = tp.codes
            # Build SVG path string
            idx = 0
            while idx < len(codes):
                c = codes[idx]
                vx, vy = verts[idx]
                sx = curr_x + (vx - xmin)
                sy = y_baseline - vy
                if c == 1: # MOVETO
                    d_list.append(f"M {sx:.2f},{sy:.2f}")
                    idx += 1
                elif c == 2: # LINETO
                    d_list.append(f"L {sx:.2f},{sy:.2f}")
                    idx += 1
                elif c == 3: # CURVE3
                    vx2, vy2 = verts[idx+1]
                    sx2 = curr_x + (vx2 - xmin)
                    sy2 = y_baseline - vy2
                    d_list.append(f"Q {sx:.2f},{sy:.2f} {sx2:.2f},{sy2:.2f}")
                    idx += 2
                elif c == 4: # CURVE4
                    vx2, vy2 = verts[idx+1]
                    vx3, vy3 = verts[idx+2]
                    sx2 = curr_x + (vx2 - xmin)
                    sy2 = y_baseline - vy2
                    sx3 = curr_x + (vx3 - xmin)
                    sy3 = y_baseline - vy3
                    d_list.append(f"C {sx:.2f},{sy:.2f} {sx2:.2f},{sy2:.2f} {sx3:.2f},{sy3:.2f}")
                    idx += 3
                elif c == 79: # CLOSEPOLY
                    d_list.append("Z")
                    idx += 1
                else:
                    idx += 1
        curr_x += widths[i] + letter_spacing
    return " ".join(d_list)

ktok_main_d = text_to_svg_path("K TO K", 54, 400, 152, font_path, letter_spacing=8)
aiml_d = text_to_svg_path("AI & ML", 18, 400, 193, font_path, letter_spacing=4)
ktok_sat_d = text_to_svg_path("K TO K", 10.5, 0, 3.8, font_path, letter_spacing=1.2)
top_label_d = text_to_svg_path("NEURAL ARCHITECTURE // SYSTEM ACTIVE", 9.5, 400, 36, mono_path, letter_spacing=2.2)
bot_label_d = text_to_svg_path("DEEP LEARNING  |  AUTOMATION  |  INTELLIGENCE", 9.5, 400, 294, mono_path, letter_spacing=2.2)

svg_final = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 320" width="800" height="320">
  <defs>
    <linearGradient id="bgGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#060812"/>
      <stop offset="50%" stop-color="#0c1224"/>
      <stop offset="100%" stop-color="#060812"/>
    </linearGradient>

    <linearGradient id="borderGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#00f5d4">
        <animate attributeName="stop-color" values="#00f5d4;#9b5de5;#f15bb5;#00bbf9;#00f5d4" dur="6s" repeatCount="indefinite"/>
      </stop>
      <stop offset="50%" stop-color="#9b5de5">
        <animate attributeName="stop-color" values="#9b5de5;#f15bb5;#00bbf9;#00f5d4;#9b5de5" dur="6s" repeatCount="indefinite"/>
      </stop>
      <stop offset="100%" stop-color="#00bbf9">
        <animate attributeName="stop-color" values="#00bbf9;#00f5d4;#9b5de5;#f15bb5;#00bbf9" dur="6s" repeatCount="indefinite"/>
      </stop>
    </linearGradient>

    <linearGradient id="textGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#ffffff"/>
      <stop offset="50%" stop-color="#00f5d4"/>
      <stop offset="100%" stop-color="#c084fc"/>
    </linearGradient>

    <linearGradient id="orbitGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#00f5d4" stop-opacity="0.95"/>
      <stop offset="50%" stop-color="#9b5de5" stop-opacity="0.4"/>
      <stop offset="100%" stop-color="#00bbf9" stop-opacity="0.95"/>
    </linearGradient>

    <filter id="glow" x="-20%" y="-20%" width="140%" height="140%">
      <feGaussianBlur stdDeviation="3" result="blur"/>
      <feMerge>
        <feMergeNode in="blur"/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>

    <clipPath id="rectClip">
      <rect x="12" y="12" width="776" height="296" rx="20" ry="20"/>
    </clipPath>

    <path id="orbitPath1" d="M 155,160 A 245,88 0 1,1 645,160 A 245,88 0 1,1 155,160" fill="none"/>
  </defs>

  <!-- Main Rectangle Background -->
  <rect x="12" y="12" width="776" height="296" rx="20" ry="20" fill="url(#bgGrad)"/>

  <g clip-path="url(#rectClip)">
    <!-- Cyber Grid -->
    <g stroke="#1e293b" stroke-width="0.7" opacity="0.45">
      <line x1="0" y1="60" x2="800" y2="60"/>
      <line x1="0" y1="110" x2="800" y2="110"/>
      <line x1="0" y1="160" x2="800" y2="160"/>
      <line x1="0" y1="210" x2="800" y2="210"/>
      <line x1="0" y1="260" x2="800" y2="260"/>
      <line x1="100" y1="0" x2="100" y2="320"/>
      <line x1="200" y1="0" x2="200" y2="320"/>
      <line x1="300" y1="0" x2="300" y2="320"/>
      <line x1="400" y1="0" x2="400" y2="320"/>
      <line x1="500" y1="0" x2="500" y2="320"/>
      <line x1="600" y1="0" x2="600" y2="320"/>
      <line x1="700" y1="0" x2="700" y2="320"/>
    </g>

    <!-- AI Neural Network Lines -->
    <g stroke="#00f5d4" stroke-width="1.2" opacity="0.3">
      <line x1="68" y1="68" x2="148" y2="118"/>
      <line x1="68" y1="68" x2="108" y2="180"/>
      <line x1="148" y1="118" x2="108" y2="180"/>
      <line x1="148" y1="118" x2="210" y2="82"/>
      <line x1="108" y1="180" x2="178" y2="245"/>
      <line x1="68" y1="242" x2="108" y2="180"/>
      <line x1="68" y1="242" x2="178" y2="245"/>

      <line x1="732" y1="68" x2="652" y2="118"/>
      <line x1="732" y1="68" x2="692" y2="180"/>
      <line x1="652" y1="118" x2="692" y2="180"/>
      <line x1="652" y1="118" x2="590" y2="82"/>
      <line x1="692" y1="180" x2="622" y2="245"/>
      <line x1="732" y1="242" x2="692" y2="180"/>
      <line x1="732" y1="242" x2="622" y2="245"/>
    </g>

    <!-- Pulsing AI Neural Nodes -->
    <g filter="url(#glow)">
      <circle cx="68" cy="68" r="4" fill="#00f5d4"><animate attributeName="r" values="2.5;5.5;2.5" dur="2.5s" repeatCount="indefinite"/></circle>
      <circle cx="148" cy="118" r="4.5" fill="#00f5d4"><animate attributeName="r" values="3;6;3" dur="3.1s" repeatCount="indefinite"/></circle>
      <circle cx="108" cy="180" r="4" fill="#00f5d4"><animate attributeName="r" values="2.5;5.5;2.5" dur="2.8s" repeatCount="indefinite"/></circle>
      <circle cx="210" cy="82" r="3.5" fill="#00bbf9"><animate attributeName="opacity" values="0.3;1;0.3" dur="2.2s" repeatCount="indefinite"/></circle>
      <circle cx="178" cy="245" r="4" fill="#00bbf9"><animate attributeName="opacity" values="0.3;1;0.3" dur="2.7s" repeatCount="indefinite"/></circle>
      <circle cx="68" cy="242" r="3.5" fill="#00f5d4"><animate attributeName="r" values="2;5;2" dur="3s" repeatCount="indefinite"/></circle>

      <circle cx="732" cy="68" r="4" fill="#c084fc"><animate attributeName="r" values="2.5;5.5;2.5" dur="2.6s" repeatCount="indefinite"/></circle>
      <circle cx="652" cy="118" r="4.5" fill="#c084fc"><animate attributeName="r" values="3;6;3" dur="3.2s" repeatCount="indefinite"/></circle>
      <circle cx="692" cy="180" r="4" fill="#c084fc"><animate attributeName="r" values="2.5;5.5;2.5" dur="2.9s" repeatCount="indefinite"/></circle>
      <circle cx="590" cy="82" r="3.5" fill="#f472b6"><animate attributeName="opacity" values="0.3;1;0.3" dur="2.4s" repeatCount="indefinite"/></circle>
      <circle cx="622" cy="245" r="4" fill="#f472b6"><animate attributeName="opacity" values="0.3;1;0.3" dur="2.8s" repeatCount="indefinite"/></circle>
      <circle cx="732" cy="242" r="3.5" fill="#c084fc"><animate attributeName="r" values="2;5;2" dur="3.1s" repeatCount="indefinite"/></circle>
    </g>

    <!-- Scanning Laser Line -->
    <rect x="12" y="12" width="776" height="2" fill="#00f5d4" opacity="0.22">
      <animate attributeName="y" values="14;304;14" dur="5s" repeatCount="indefinite"/>
    </rect>

    <!-- Back Half of 3D Orbit Ring -->
    <path d="M 155,160 A 245,88 0 0,1 645,160" fill="none" stroke="url(#orbitGrad)" stroke-width="2.2" stroke-dasharray="8 6" opacity="0.6">
      <animate attributeName="stroke-dashoffset" from="0" to="56" dur="2s" repeatCount="indefinite"/>
    </path>
    <ellipse cx="400" cy="160" rx="260" ry="98" fill="none" stroke="#9b5de5" stroke-width="1" opacity="0.25"/>

    <!-- Center Ambient Aura -->
    <ellipse cx="400" cy="160" rx="165" ry="70" fill="#7e22ce" opacity="0.16"/>

    <!-- CENTER LOGO VECTOR TEXT: K TO K & AI & ML -->
    <g>
      <!-- Glow Layer behind K TO K -->
      <path d="{ktok_main_d}" fill="#00f5d4" opacity="0.4" filter="url(#glow)"/>
      <!-- Sharp Foreground K TO K -->
      <path d="{ktok_main_d}" fill="url(#textGrad)"/>

      <!-- AI & ML Badge Box -->
      <rect x="312" y="170" width="176" height="34" rx="17" fill="#0b1120" stroke="#00f5d4" stroke-width="1.8"/>

      <!-- AI & ML Vector Path -->
      <path d="{aiml_d}" fill="#00f5d4"/>
    </g>

    <!-- Front Half of 3D Orbit Ring -->
    <path d="M 645,160 A 245,88 0 0,1 155,160" fill="none" stroke="url(#orbitGrad)" stroke-width="2.5" opacity="0.9"/>

    <!-- Orbiting "K TO K" Satellite 1 -->
    <g>
      <rect x="-38" y="-13" width="76" height="26" rx="13" fill="#090d16" stroke="#00f5d4" stroke-width="1.6"/>
      <path d="{ktok_sat_d}" fill="#00f5d4"/>
      <animateMotion dur="7s" repeatCount="indefinite">
        <mpath href="#orbitPath1"/>
      </animateMotion>
    </g>

    <!-- Orbiting "K TO K" Satellite 2 -->
    <g>
      <rect x="-38" y="-13" width="76" height="26" rx="13" fill="#090d16" stroke="#c084fc" stroke-width="1.6"/>
      <path d="{ktok_sat_d}" fill="#e879f9"/>
      <animateMotion dur="7s" begin="-3.5s" repeatCount="indefinite">
        <mpath href="#orbitPath1"/>
      </animateMotion>
    </g>

    <!-- Orbiting Energy Orbs -->
    <circle r="5" fill="#00f5d4" filter="url(#glow)">
      <animateMotion dur="7s" begin="-1.75s" repeatCount="indefinite">
        <mpath href="#orbitPath1"/>
      </animateMotion>
    </circle>
    <circle r="5" fill="#f15bb5" filter="url(#glow)">
      <animateMotion dur="7s" begin="-5.25s" repeatCount="indefinite">
        <mpath href="#orbitPath1"/>
      </animateMotion>
    </circle>

    <!-- Corner Brackets -->
    <path d="M 28,46 L 28,28 L 46,28" fill="none" stroke="#00f5d4" stroke-width="3" stroke-linecap="round"/>
    <path d="M 754,28 L 772,28 L 772,46" fill="none" stroke="#00f5d4" stroke-width="3" stroke-linecap="round"/>
    <path d="M 28,274 L 28,292 L 46,292" fill="none" stroke="#c084fc" stroke-width="3" stroke-linecap="round"/>
    <path d="M 754,292 L 772,292 L 772,274" fill="none" stroke="#c084fc" stroke-width="3" stroke-linecap="round"/>

    <!-- Top & Bottom Tech Labels -->
    <path d="{top_label_d}" fill="#94a3b8"/>
    <path d="{bot_label_d}" fill="#94a3b8"/>
  </g>

  <!-- Outer Glowing Rectangle Border -->
  <rect x="12" y="12" width="776" height="296" rx="20" ry="20" fill="none" stroke="url(#borderGrad)" stroke-width="3"/>
</svg>
'''

with open("k-to-k-ai-ml-github-logo.svg", "w", encoding="utf-8") as f:
    f.write(svg_final)

print("Final animated SVG generated successfully!")
