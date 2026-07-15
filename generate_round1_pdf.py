import os
from fpdf import FPDF

# Find a Unicode TTF font on Windows
import glob
possible_fonts = []
for root in [
    'C:\\Windows\\Fonts',
    'C:\\Windows\\WinSxS\\*\\fonts',
]:
    for ext in ['*.ttf', '*.TTF']:
        possible_fonts.extend(glob.glob(os.path.join(root, ext), recursive=True))

# Look for DejaVu or similar Unicode fonts, fallback to any TTF with good Unicode coverage
unicode_font = None
preferred = ['DejaVuSans.ttf', 'DejaVuSans', 'arial.ttf', 'Arial.ttf', 'segoeui.ttf', 'SegoeUI.ttf', 'calibri.ttf', 'Calibri.ttf', 'tahoma.ttf', 'Tahoma.ttf']
for p in preferred:
    matches = [f for f in possible_fonts if p.lower() in f.lower()]
    if matches:
        unicode_font = matches[0]
        break
if not unicode_font and possible_fonts:
    unicode_font = possible_fonts[0]  # fallback

if unicode_font:
    print(f"Using font: {unicode_font}")
else:
    print("WARNING: No TTF font found, falling back to ASCII")

class Round1PDF(FPDF):
    def __init__(self):
        super().__init__('P', 'mm', 'A4')
        self.set_auto_page_break(False)
        if unicode_font:
            self.add_font('Uni', '', unicode_font)
            # Same TTF for bold/italic (fpdf2 will fake the style)
            self.add_font('Uni', 'B', unicode_font)
            self.add_font('Uni', 'I', unicode_font)
        else:
            print("WARNING: no Unicode font, using Helvetica (ASCII only)")
        
        self.bg_dark = (10, 14, 26)
        self.bg_card = (26, 31, 53)
        self.green = (34, 214, 140)
        self.cyan = (6, 182, 212)
        self.blue = (59, 130, 246)
        self.yellow = (245, 158, 11)
        self.purple = (139, 92, 246)
        self.white = (240, 244, 255)
        self.gray = (148, 163, 184)
        self.muted = (100, 116, 139)

    def set_font(self, family='', style='', size=10):
        if not family or family == 'Helvetica':
            family = 'Uni' if unicode_font else 'Helvetica'
        super().set_font(family, style, size)

    def easy_font(self, style='', size=10):
        """Helper: call set_font with default family."""
        self.set_font('', style, size)

    def header_bg(self):
        self.set_fill_color(*self.bg_dark)
        self.rect(0, 0, 210, 297, 'F')

    def top_bar(self, text):
        self.set_fill_color(*self.bg_card)
        self.rect(14, 12, 182, 8, 'F')
        self.easy_font('', 7)
        self.set_text_color(*self.green)
        self.cell(0, 8, f'  {text}', align='C', new_x='LMARGIN', new_y='NEXT')
        self.ln(2)

    def title_block(self, label, subtitle, accent_color):
        self.set_fill_color(*self.bg_card)
        self.rect(14, 24, 182, 26, 'F')
        self.set_fill_color(*accent_color)
        self.rect(14, 24, 3, 26, 'F')
        self.set_xy(22, 27)
        self.easy_font('B', 14)
        self.set_text_color(*self.white)
        self.cell(0, 7, label, new_x='LMARGIN', new_y='NEXT')
        self.set_x(22)
        self.easy_font('', 8)
        self.set_text_color(*self.gray)
        self.cell(0, 5, subtitle, new_x='LMARGIN', new_y='NEXT')
        self.ln(8)

    def info_card(self, x, y, w, h, label, body, accent, text_size=8, body_color=None):
        if body_color is None:
            body_color = self.white
        self.set_fill_color(*self.bg_card)
        self.rect(x, y, w, h, 'F')
        self.set_fill_color(*accent)
        self.rect(x, y, 2.5, h, 'F')
        self.set_xy(x + 6, y + 3)
        self.easy_font('B', 7)
        self.set_text_color(*accent)
        self.cell(0, 4, label.upper())
        self.easy_font('', text_size)
        self.set_text_color(*body_color)
        self.set_xy(x + 6, y + 9)
        self.multi_cell(w - 12, 4.2, body)

    def team_footer(self, y, subtitle):
        self.set_y(y)
        self.easy_font('', 6)
        self.set_text_color(*self.muted)
        self.cell(0, 4, f'Team Cosmos  |  Stellar Hack 2026  |  Round 1 -- {subtitle}', align='C')


# ================================================================
# CREATE PDF
# ================================================================
pdf = Round1PDF()

# ========================
# PAGE 1: UNIVERSE CARD
# ========================
pdf.add_page()
pdf.header_bg()
pdf.top_bar('STELLAR HACK . THE VIBE-A-THON 2026')
pdf.title_block('UNIVERSE CARD', 'Theme: Tomorrow\'s Earth - Solar, Green, Sustainable', pdf.green)

# Universe Name
pdf.info_card(18, 63, 80, 14, 'Universe Name', 'EcoPulse: Orion Tower', pdf.green, 10)

# World Description
pdf.info_card(18, 81, 80, 34, 'World Description',
    'Year 2035. A net-zero smart city powered entirely by renewables. '
    'Orion Tower is a 42-story mixed-use beacon of sustainable urban living '
    '- generating its own energy, tracking every watt, and proving that '
    'green buildings can be both profitable and beautiful.',
    pdf.green, 7.5)

# Key Technologies
pdf.info_card(18, 119, 80, 30, 'Key Technologies',
    '- Rooftop Bifacial Solar PV (650 kWp)\n'
    '- IoT Energy Sensors (200+ nodes)\n'
    '- AI-Driven Smart HVAC System\n'
    '- Battery Storage (2 MWh)\n'
    '- Real-time Energy Management System',
    pdf.green, 7.5)

# Primary Users
pdf.info_card(18, 153, 80, 22, 'Primary Users',
    '- Alex - Building Sustainability Mgr\n'
    '- Facilities Operations Team\n'
    '- Chief Sustainability Officer\n'
    '- Tenants & Occupants',
    pdf.green, 7.5)

# Right Column - Visual Identity
pdf.info_card(108, 63, 84, 34, 'Visual Identity',
    'Design Language:\n'
    '- Dark futuristic theme (#0A0E1A)\n'
    '- Neon green + cyan accent palette\n'
    '- Clean data-driven aesthetic\n'
    '- Glassmorphism card design\n'
    '- Smooth micro-animations\n'
    '- Monospace numerals for data',
    pdf.cyan, 7.5)

# Mood & Atmosphere
pdf.info_card(108, 101, 84, 32, 'Mood & Atmosphere',
    'Calm, optimistic, data-empowered. The interface '
    'feels alive but never chaotic. Every pixel communicates '
    'transparency and control. Inspired by nature\'s '
    'rhythms - sunrise solar curves, seasonal patterns, '
    'breathing animations on live data.',
    pdf.cyan, 7.5)

# Theme badge
pdf.set_fill_color(20, 50, 35)
pdf.rect(108, 137, 84, 12, 'F')
pdf.easy_font('B', 7.5)
pdf.set_text_color(*pdf.green)
pdf.set_xy(112, 139)
pdf.cell(0, 8, 'THEME: TOMORROW\'S EARTH')

# Tech Stack badge
pdf.info_card(108, 153, 84, 22, 'Tech Stack',
    '- HTML5 / CSS3 / JavaScript\n'
    '- Chart.js (visualizations)\n'
    '- Progressive Web App ready\n'
    '- Responsive: desktop to mobile',
    pdf.cyan, 7.5)

# Bottom quote
pdf.set_y(190)
pdf.set_fill_color(*pdf.bg_card)
pdf.rect(14, 190, 182, 10, 'F')
pdf.easy_font('I', 7)
pdf.set_text_color(*pdf.muted)
pdf.cell(0, 10, '  "The best way to predict the future is to build it sustainably."', align='C', new_x='LMARGIN', new_y='NEXT')

pdf.team_footer(208, 'Universe Card')

# ========================
# PAGE 2: MISSION CARD
# ========================
pdf.add_page()
pdf.header_bg()
pdf.top_bar('STELLAR HACK . THE VIBE-A-THON 2026')
pdf.title_block('MISSION CARD', 'EcoPulse: Orion Tower - Smart Building Sustainability Dashboard', pdf.blue)

# Background
pdf.info_card(18, 58, 174, 36, 'Background',
    'Buildings consume 40% of global energy and produce 33% of all '
    'carbon emissions. Yet most building managers operate with blind '
    'spots - monthly bills, sporadic audits, and disconnected sensor '
    'data. In a world racing toward net-zero, real-time visibility into '
    'energy flows is no longer a luxury - it\'s a necessity. '
    'Orion Tower, a flagship smart building in the city of Neo Haven, '
    'aims to be the proving ground for AI-driven sustainable operations.',
    pdf.blue, 8)

# Problem Statement
pdf.info_card(18, 100, 174, 24, 'Problem Statement',
    'Building managers lack a unified, real-time view of energy consumption, '
    'on-site generation, and carbon impact - making it impossible to detect '
    'anomalies, optimize loads, or track sustainability goals hour-by-hour.',
    pdf.yellow, 8.5)

# Primary User
pdf.info_card(18, 130, 174, 30, 'Primary User: Alex',
    'Alex is the Building Sustainability Manager at Orion Tower. They are '
    'data-savvy but time-poor - juggling HVAC schedules, tenant comfort '
    'complaints, solar array performance, and corporate ESG reporting. '
    'Alex needs an at-a-glance command center that surfaces what matters: '
    'spikes, savings, and suggestions.',
    pdf.green, 8)

# Round 2 Objective
pdf.info_card(18, 166, 174, 34, 'Round 2 Objective',
    'Build an interactive, real-time frontend dashboard that gives Alex:\n'
    '- Live energy consumption & solar generation tracking (24h chart)\n'
    '- Carbon footprint monitoring with daily targets\n'
    '- Zone-level energy breakdown (by floor / use type)\n'
    '- AI-powered smart alerts with actionable recommendations\n'
    '- Overall sustainability score with benchmarking',
    pdf.purple, 8)

# Bottom quote
pdf.set_y(220)
pdf.set_fill_color(*pdf.bg_card)
pdf.rect(14, 220, 182, 10, 'F')
pdf.easy_font('I', 7)
pdf.set_text_color(*pdf.muted)
pdf.cell(0, 10, '  "Every watt measured is a watt saved."', align='C', new_x='LMARGIN', new_y='NEXT')

pdf.team_footer(238, 'Mission Card')

# ========================
# PAGE 3: DASHBOARD BLUEPRINT
# ========================
pdf.add_page()
pdf.header_bg()
pdf.top_bar('STELLAR HACK . THE VIBE-A-THON 2026')
pdf.title_block('DASHBOARD BLUEPRINT', 'EcoPulse - Wireframe Layout & User Journey', pdf.cyan)

# Layout Overview
pdf.set_fill_color(*pdf.bg_card)
pdf.rect(18, 56, 174, 68, 'F')
pdf.set_fill_color(*pdf.cyan)
pdf.rect(18, 56, 3, 68, 'F')
pdf.set_xy(26, 60)
pdf.easy_font('B', 8)
pdf.set_text_color(*pdf.cyan)
pdf.cell(0, 4, 'PAGE LAYOUT (TOP-DOWN)')

# Draw wireframe blocks
def draw_block(x, y, w, h, label, sublabel, color):
    pdf.set_fill_color(32, 38, 65)
    pdf.rect(x, y, w, h, 'F')
    pdf.set_fill_color(*color)
    pdf.rect(x, y, 2, h, 'F')
    pdf.easy_font('', 6.5)
    pdf.set_text_color(*pdf.white)
    pdf.set_xy(x + 4, y + 2)
    pdf.cell(0, 3, label)
    if sublabel:
        pdf.easy_font('', 5)
        pdf.set_text_color(*pdf.muted)
        pdf.set_xy(x + 4, y + 6)
        pdf.cell(0, 3, sublabel)

draw_block(26, 68, 158, 8, 'HEADER: Logo | Building Name | Live Time | Live Status', '', pdf.green)
draw_block(26, 78, 158, 12, 'KPI ROW: Energy | Solar | Carbon | Savings', '[4 cards with count-ups & trends]', pdf.yellow)
draw_block(26, 92, 102, 16, 'ENERGY CONSUMPTION CHART (24h)', '[Line chart: Grid vs Solar, tooltips]', pdf.blue)
draw_block(130, 92, 54, 16, 'ENERGY MIX', '[Doughnut: Source breakdown]', pdf.purple)
draw_block(26, 110, 50, 14, 'ZONE CONSUMPTION', '[Floor/zone bars]', pdf.cyan)
draw_block(78, 110, 50, 14, 'SMART ALERTS', '[AI recommendations]', pdf.yellow)
draw_block(130, 110, 54, 14, 'SUST. SCORE', '[Ring gauge + stats]', pdf.green)

# Navigation
pdf.info_card(18, 132, 174, 22, 'Navigation Structure',
    'Single-page dashboard with 4 tabbed views:\n'
    '- Overview - Default landing with all KPIs, charts, and alerts\n'
    '- Zones - Deep dive: per-floor energy breakdown with filters\n'
    '- Analytics - Historical trends, exportable reports, benchmarking\n'
    '- Settings - Configure alerts, building parameters, preferences',
    pdf.blue, 7.5)

# User Journey
pdf.info_card(18, 160, 174, 38, 'User Journey',
    'Step 1 -> Alex opens EcoPulse, sees Overview. 4 KPI cards show today\'s '
    'headline numbers with animated count-ups.\n'
    'Step 2 -> A yellow alert catches the eye: "HVAC 23% above optimal." One click '
    'expands the insight with a recommended setpoint adjustment.\n'
    'Step 3 -> Alex switches to Zones tab to verify: Floor 8-12 HVAC confirms the story. '
    'Bars visualize the load distribution.\n'
    'Step 4 -> Back in Overview, the Sustainability Score shows 82/100. Alex notes the '
    '5.7% carbon under-target and schedules a team review.\n'
    'Step 5 -> Alex sets a recurring peak-demand alert and exports the day\'s report for the CSO.',
    pdf.green, 7.5)

# Key Interactions
pdf.info_card(18, 204, 174, 18, 'Key Interactions & Micro-Features',
    'Hover tooltips on all data points  |  Click alert to expand recommendation  |  '
    'Animated count-ups on load  |  Real-time data refresh every 4s  |  '
    'Tab-based view switching  |  Export report as PDF  |  Responsive grid (4->2->1 col)',
    pdf.yellow, 7.5)

# Bottom quote
pdf.set_y(238)
pdf.set_fill_color(*pdf.bg_card)
pdf.rect(14, 238, 182, 10, 'F')
pdf.easy_font('I', 7)
pdf.set_text_color(*pdf.muted)
pdf.cell(0, 10, '  "Prototype the future. Build what matters."', align='C', new_x='LMARGIN', new_y='NEXT')

pdf.team_footer(256, 'Dashboard Blueprint')

# ===== SAVE =====
output_dir = r'C:\Users\Bhavishya\OneDrive\Personal\Desktop\OpenWork Casual\ecopulse-dashboard'
os.makedirs(output_dir, exist_ok=True)
output_path = os.path.join(output_dir, 'Round1_Submission_EcoPulse.pdf')
pdf.output(output_path)
print(f'PDF saved to: {output_path}')
print(f'Size: {os.path.getsize(output_path)} bytes')
print(f'Pages: {pdf.pages_count}')
