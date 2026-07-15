import os
from fpdf import FPDF

# Paths
BG_PATH = r'C:\Users\BHAVIS~1\AppData\Local\Temp\opencode\template_bg.png'
OUTPUT_DIR = r'C:\Users\Bhavishya\OneDrive\Personal\Desktop\OpenWork Casual\ecopulse-dashboard'
OUTPUT_PATH = os.path.join(OUTPUT_DIR, 'Round1_Submission_EcoPulse.pdf')

class TemplatePDF(FPDF):
    def __init__(self):
        super().__init__('P', 'mm', 'A4')
        self.set_auto_page_break(False)
        # Colors (matching the dashboard dark theme)
        self.bg_card = (26, 31, 53)
        self.green = (34, 214, 140)
        self.cyan = (6, 182, 212)
        self.blue = (59, 130, 246)
        self.yellow = (245, 158, 11)
        self.purple = (139, 92, 246)
        self.white = (240, 244, 255)
        self.gray = (148, 163, 184)
        self.muted = (100, 116, 139)
        self.dark_overlay = (10, 14, 26)

    def add_bg(self):
        """Add template background, scaled to A4."""
        if os.path.exists(BG_PATH):
            self.image(BG_PATH, x=0, y=0, w=210, h=297)

    def overlay_card(self, x, y, w, h, alpha=0.85):
        """Semi-transparent card overlay."""
        self.set_fill_color(*self.bg_card)
        # Since fpdf2 doesn't have easy alpha for fill, we use a dark rect
        self.set_fill_color(*self.dark_overlay)
        self.rect(x, y, w, h, 'F')
        self.set_fill_color(*self.bg_card)
        self.rect(x, y, w, h, 'F')

    def accent_bar(self, x, y, h, color):
        self.set_fill_color(*color)
        self.rect(x, y, 3, h, 'F')

    def section_title(self, x, y, text, color, size=10):
        self.set_xy(x, y)
        self.set_text_color(*color)
        self.set_font('Helvetica', 'B', size)
        self.cell(0, 5, text.upper(), new_x='LMARGIN', new_y='NEXT')

    def body_text(self, x, y, text, size=8, color=None, max_w=170):
        if color is None:
            color = self.white
        self.set_xy(x, y)
        self.set_text_color(*color)
        self.set_font('Helvetica', '', size)
        self.multi_cell(max_w, 4.2, text, new_x='LMARGIN', new_y='NEXT')

    def info_block(self, x, y, w, h, label, body, accent, text_size=8):
        """A card with accent bar on left."""
        # Card background
        self.set_fill_color(16, 20, 35)
        self.rect(x, y, w, h, 'F')
        self.set_fill_color(22, 28, 46)
        self.rect(x+1, y+1, w-2, h-2, 'F')
        # Accent bar
        self.set_fill_color(*accent)
        self.rect(x, y, 2.5, h, 'F')
        # Label
        self.set_xy(x + 6, y + 2.5)
        self.set_font('Helvetica', 'B', 7)
        self.set_text_color(*accent)
        self.cell(0, 4, label.upper(), new_x='LMARGIN', new_y='NEXT')
        # Body
        self.set_xy(x + 6, y + 8)
        self.set_font('Helvetica', '', text_size)
        self.set_text_color(*self.white)
        self.multi_cell(w - 12, 4, body, new_x='LMARGIN', new_y='NEXT')


# ================================================================
# BUILD PDF
# ================================================================
pdf = TemplatePDF()

# ========================
# PAGE 1: TEAM INFO
# ========================
pdf.add_page()
pdf.add_bg()

# Slight darken overlay using semi-transparent-like approach (dark + card overlay)
# The main overlay_card will handle the card area darkness

# Title card
pdf.overlay_card(25, 55, 160, 185)

# Stellar Hack branding
pdf.set_font('Helvetica', 'B', 10)
pdf.set_text_color(*pdf.green)
pdf.set_xy(30, 68)
pdf.cell(0, 6, 'STELLAR HACK 2026', new_x='LMARGIN', new_y='NEXT')
pdf.set_font('Helvetica', 'I', 7)
pdf.set_text_color(*pdf.muted)
pdf.set_xy(30, 75)
pdf.cell(0, 4, 'THE VIBE-A-THON  |  Round 1 Submission', new_x='LMARGIN', new_y='NEXT')

# Divider
pdf.set_draw_color(*pdf.green)
pdf.set_line_width(0.4)
pdf.line(30, 84, 180, 84)

# Team Name
pdf.set_font('Helvetica', 'B', 18)
pdf.set_text_color(*pdf.white)
pdf.set_xy(30, 96)
pdf.cell(0, 10, 'Team Cosmos', new_x='LMARGIN', new_y='NEXT')

# Tagline
pdf.set_font('Helvetica', 'I', 9)
pdf.set_text_color(*pdf.gray)
pdf.set_xy(30, 109)
pdf.cell(0, 5, '"Create a Universe. Define a Mission. Prototype the Future."', new_x='LMARGIN', new_y='NEXT')

# Divider
pdf.set_draw_color(42, 49, 80)
pdf.set_line_width(0.3)
pdf.line(30, 120, 180, 120)

# Members
pdf.set_font('Helvetica', 'B', 10)
pdf.set_text_color(*pdf.cyan)
pdf.set_xy(30, 130)
pdf.cell(0, 6, 'TEAM MEMBERS', new_x='LMARGIN', new_y='NEXT')
pdf.set_font('Helvetica', '', 10)
pdf.set_text_color(*pdf.white)
pdf.set_xy(30, 140)
pdf.cell(0, 6, 'Bhavishya', new_x='LMARGIN', new_y='NEXT')
# (Add more members as needed)
pdf.set_xy(30, 150)
pdf.set_font('Helvetica', '', 8)
pdf.set_text_color(*pdf.gray)
pdf.cell(0, 5, '(Individual participant)', new_x='LMARGIN', new_y='NEXT')

# Divider
pdf.set_draw_color(42, 49, 80)
pdf.set_line_width(0.3)
pdf.line(30, 165, 180, 165)

# Theme Chosen
pdf.set_font('Helvetica', 'B', 10)
pdf.set_text_color(*pdf.green)
pdf.set_xy(30, 175)
pdf.cell(0, 6, 'THEME CHOSEN', new_x='LMARGIN', new_y='NEXT')
pdf.set_font('Helvetica', 'B', 14)
pdf.set_text_color(*pdf.white)
pdf.set_xy(30, 186)
pdf.cell(0, 8, "Tomorrow's Earth", new_x='LMARGIN', new_y='NEXT')
pdf.set_font('Helvetica', '', 9)
pdf.set_text_color(*pdf.gray)
pdf.set_xy(30, 197)
pdf.cell(0, 5, 'Solar  |  Green  |  Sustainable', new_x='LMARGIN', new_y='NEXT')

# Project name
pdf.set_draw_color(42, 49, 80)
pdf.set_line_width(0.3)
pdf.line(30, 212, 180, 212)

pdf.set_font('Helvetica', 'B', 9)
pdf.set_text_color(*pdf.gray)
pdf.set_xy(30, 219)
pdf.cell(0, 5, 'PROJECT', new_x='LMARGIN', new_y='NEXT')
pdf.set_font('Helvetica', 'B', 12)
pdf.set_text_color(*pdf.white)
pdf.set_xy(30, 228)
pdf.cell(0, 7, 'EcoPulse: Orion Tower', new_x='LMARGIN', new_y='NEXT')

# ========================
# PAGE 2: UNIVERSE CARD
# ========================
pdf.add_page()
pdf.add_bg()

# Main card
pdf.overlay_card(14, 14, 182, 270)

# Header bar
pdf.set_fill_color(32, 38, 65)
pdf.rect(14, 14, 182, 12, 'F')
pdf.set_fill_color(*pdf.green)
pdf.rect(14, 14, 3, 12, 'F')
pdf.set_font('Helvetica', 'B', 7)
pdf.set_text_color(*pdf.green)
pdf.set_xy(22, 16)
pdf.cell(0, 4, 'STELLAR HACK 2026  |  ROUND 1', new_x='LMARGIN', new_y='NEXT')
pdf.set_font('Helvetica', 'B', 12)
pdf.set_text_color(*pdf.white)
pdf.set_xy(22, 22)
pdf.cell(0, 5, 'UNIVERSE CARD', new_x='LMARGIN', new_y='NEXT')

# Universe Setting section
pdf.info_block(22, 34, 166, 22, 'Universe Setting',
    'Year 2035. A net-zero smart city powered entirely by renewables. '
    'Orion Tower is a 42-story mixed-use beacon of sustainable urban living, '
    'generating its own energy and tracking every watt.',
    pdf.green, 8)

# World Description
pdf.info_block(22, 60, 166, 38, 'World Description',
    'Neo Haven is a purpose-built sustainable metropolis on the Pacific coast. '
    'Orion Tower stands at its center - a living laboratory for green technology. '
    'The building houses offices, co-working spaces, retail, a hotel, and a '
    'rooftop solar farm. Every floor is sensor-laden, feeding data into an '
    'AI-powered energy management system that optimizes consumption in real time. '
    'The building is designed to achieve net-zero by 2038, and EcoPulse is the '
    'command center that makes this mission visible.',
    pdf.cyan, 8)

# Left column: Tech + Visual Identity
pdf.info_block(22, 102, 80, 50, 'Key Technologies',
    '- Rooftop Bifacial Solar PV (650 kWp)\n'
    '- IoT Energy Sensors (200+ nodes)\n'
    '- AI-Driven Smart HVAC System\n'
    '- Battery Storage (2 MWh Tesla Megapack)\n'
    '- Real-time Energy Management System\n'
    '- Smart lighting & EV charging infrastructure',
    pdf.green, 7.5)

pdf.info_block(22, 156, 80, 40, 'Visual Identity',
    'Design Language:\n'
    '- Dark futuristic theme (#0A0E1A)\n'
    '- Neon green + cyan accent palette\n'
    '- Clean data-driven aesthetic\n'
    '- Glassmorphism card design\n'
    '- Monospace numerals for data\n'
    '- Smooth micro-animations',
    pdf.cyan, 7.5)

# Right column: Users + Mood
pdf.info_block(108, 102, 80, 36, 'Primary Users',
    '- Alex (Building Sustainability Manager)\n'
    '- Facilities Operations Team\n'
    '- Chief Sustainability Officer\n'
    '- Building Tenants & Occupants\n'
    '- ESG / Corporate Reporting',
    pdf.purple, 7.5)

pdf.info_block(108, 142, 80, 54, 'Mood & Atmosphere',
    'Calm, optimistic, and data-empowered. '
    'The interface feels alive but never chaotic. '
    'Every pixel communicates transparency and control. '
    'Inspired by nature\'s rhythms:\n\n'
    '- Sunrise solar generation curves\n'
    '- Seasonal energy pattern visualizations\n'
    '- Breathing animations on live data\n'
    '- Ambient glow effects\n'
    '- Nature-inspired color palette',
    pdf.cyan, 7.5)

# Theme badge at bottom
pdf.set_fill_color(20, 50, 35)
pdf.rect(22, 210, 80, 10, 'F')
pdf.set_font('Helvetica', 'B', 7)
pdf.set_text_color(*pdf.green)
pdf.set_xy(26, 212)
pdf.cell(0, 6, 'THEME: TOMORROW\'S EARTH', new_x='LMARGIN', new_y='NEXT')

pdf.set_fill_color(20, 40, 50)
pdf.rect(108, 210, 80, 10, 'F')
pdf.set_font('Helvetica', 'B', 7)
pdf.set_text_color(*pdf.cyan)
pdf.set_xy(112, 212)
pdf.cell(0, 6, 'TEAM: COSMOS', new_x='LMARGIN', new_y='NEXT')

# Bottom quote
pdf.set_fill_color(16, 20, 35)
pdf.rect(22, 230, 166, 10, 'F')
pdf.set_font('Helvetica', 'I', 7)
pdf.set_text_color(*pdf.muted)
pdf.cell(0, 10, '   "The best way to predict the future is to build it sustainably."', align='C', new_x='LMARGIN', new_y='NEXT')

# ========================
# PAGE 3: MISSION CARD
# ========================
pdf.add_page()
pdf.add_bg()
pdf.overlay_card(14, 14, 182, 270)

# Header
pdf.set_fill_color(32, 38, 65)
pdf.rect(14, 14, 182, 12, 'F')
pdf.set_fill_color(*pdf.blue)
pdf.rect(14, 14, 3, 12, 'F')
pdf.set_font('Helvetica', 'B', 7)
pdf.set_text_color(*pdf.blue)
pdf.set_xy(22, 16)
pdf.cell(0, 4, 'STELLAR HACK 2026  |  ROUND 1', new_x='LMARGIN', new_y='NEXT')
pdf.set_font('Helvetica', 'B', 12)
pdf.set_text_color(*pdf.white)
pdf.set_xy(22, 22)
pdf.cell(0, 5, 'MISSION CARD', new_x='LMARGIN', new_y='NEXT')

# Background
pdf.info_block(22, 36, 166, 34, 'Background',
    'Buildings consume 40% of global energy and produce 33% of all carbon '
    'emissions. Yet most building managers operate with blind spots - monthly '
    'bills, sporadic audits, and disconnected sensor data. In a world racing '
    'toward net-zero, real-time visibility into energy flows is no longer a '
    'luxury - it is a necessity. Orion Tower, a flagship smart building in '
    'the city of Neo Haven, aims to be the proving ground for AI-driven '
    'sustainable operations.',
    pdf.blue, 8)

# Problem Statement
pdf.info_block(22, 76, 166, 24, 'Problem Statement',
    'Building managers lack a unified, real-time view of energy consumption, '
    'on-site generation, and carbon impact - making it impossible to detect '
    'anomalies, optimize loads, or track sustainability goals hour-by-hour.',
    pdf.yellow, 8.5)

# Primary User
pdf.info_block(22, 106, 166, 28, 'Primary User: Alex',
    'Alex is the Building Sustainability Manager at Orion Tower. They are '
    'data-savvy but time-poor - juggling HVAC schedules, tenant comfort '
    'complaints, solar array performance, and corporate ESG reporting. '
    'Alex needs an at-a-glance command center that surfaces what matters: '
    'spikes, savings, and suggestions.',
    pdf.green, 8)

# User Needs
pdf.info_block(22, 140, 80, 38, 'User Needs',
    '- Instant visibility into energy usage\n'
    '- Early warning on anomalies\n'
    '- Clear carbon tracking vs targets\n'
    '- Actionable recommendations\n'
    '- Easy export for reporting\n'
    '- Mobile access for on-the-go',
    pdf.yellow, 7.5)

# User Pain Points
pdf.info_block(108, 140, 80, 38, 'Pain Points',
    '- Data scattered across 6 platforms\n'
    '- Monthly reports are always stale\n'
    '- Cannot correlate weather with usage\n'
    '- No visibility into solar ROI\n'
    '- Tenant complaints take days to investigate\n'
    '- ESG audits are manual & painful',
    pdf.purple, 7.5)

# Round 2 Objective
pdf.info_block(22, 184, 166, 38, 'Round 2 Objective',
    'Build an interactive, real-time frontend dashboard that gives Alex:\n\n'
    '- Live energy consumption & solar generation tracking (24h chart)\n'
    '- Carbon footprint monitoring with daily targets\n'
    '- Zone-level energy breakdown (by floor / use type)\n'
    '- AI-powered smart alerts with actionable recommendations\n'
    '- Overall sustainability score with benchmarking',
    pdf.cyan, 8)

# Bottom
pdf.set_fill_color(16, 20, 35)
pdf.rect(22, 232, 166, 10, 'F')
pdf.set_font('Helvetica', 'I', 7)
pdf.set_text_color(*pdf.muted)
pdf.cell(0, 10, '   "Every watt measured is a watt saved."', align='C', new_x='LMARGIN', new_y='NEXT')

# ========================
# PAGE 4: DASHBOARD LAYOUT
# ========================
pdf.add_page()
pdf.add_bg()
pdf.overlay_card(14, 14, 182, 270)

# Header
pdf.set_fill_color(32, 38, 65)
pdf.rect(14, 14, 182, 12, 'F')
pdf.set_fill_color(*pdf.cyan)
pdf.rect(14, 14, 3, 12, 'F')
pdf.set_font('Helvetica', 'B', 7)
pdf.set_text_color(*pdf.cyan)
pdf.set_xy(22, 16)
pdf.cell(0, 4, 'STELLAR HACK 2026  |  ROUND 1', new_x='LMARGIN', new_y='NEXT')
pdf.set_font('Helvetica', 'B', 12)
pdf.set_text_color(*pdf.white)
pdf.set_xy(22, 22)
pdf.cell(0, 5, 'DASHBOARD LAYOUT', new_x='LMARGIN', new_y='NEXT')

# Layout wireframe
pdf.info_block(22, 34, 166, 58, 'Page Layout (Top-Down)',
    'The dashboard follows a single-page, information-hierarchy design:\n\n'
    '  [1] HEADER - Logo, building name, live clock, status badge\n'
    '  [2] KPI ROW - 4 metric cards: Energy | Solar | Carbon | Savings\n'
    '  [3] CHARTS - 24h Energy Consumption line chart + Energy Mix doughnut\n'
    '  [4] MIDDLE ROW - Zone consumption bars | Smart alerts | Sustainability score\n'
    '  [5] FOOTER - Export, settings, navigation tabs',
    pdf.cyan, 7.5)

# Navigation
pdf.info_block(22, 98, 166, 40, 'Navigation Structure',
    'Single-page dashboard with 4 tabbed views:\n\n'
    '- Overview: Default landing with all KPIs, charts, and live alerts\n'
    '- Zones: Deep-dive into per-floor / per-zone energy breakdown\n'
    '- Analytics: Historical trends, exportable reports, benchmarking\n'
    '- Settings: Configure alert thresholds, building parameters, user prefs',
    pdf.blue, 8)

# Key Interactions
pdf.info_block(22, 144, 166, 22, 'Key Interactions',
    'Hover tooltips on all data points  |  Click alert to expand recommendation  |  '
    'Animated count-ups on load  |  Real-time data refresh every 4s  |  '
    'Tab-based view switching  |  Export report as PDF  |  Responsive grid',
    pdf.yellow, 8)

# Tech Stack
pdf.info_block(22, 172, 166, 24, 'Tech Stack',
    'HTML5 / CSS3 / JavaScript  |  Chart.js for interactive visualizations  |  '
    'CSS Grid & Flexbox for responsive layout  |  PWA-ready  |  '
    'GSAP / Framer Motion for micro-animations  |  No backend required',
    pdf.green, 8)

# User Journey
pdf.info_block(22, 202, 166, 38, 'User Journey',
    'Step 1: Alex opens EcoPulse, sees Overview with animated KPI count-ups.\n'
    'Step 2: A yellow alert flags "HVAC 23% above optimal." One click expands the insight.\n'
    'Step 3: Alex switches to Zones tab to verify - Floor 8-12 bars confirm the story.\n'
    'Step 4: Sustainability Score shows 82/100 with 5.7% carbon under-target.\n'
    'Step 5: Alex sets a recurring peak-demand alert and exports the daily report.',
    pdf.purple, 7.5)

# Bottom
pdf.set_fill_color(16, 20, 35)
pdf.rect(22, 248, 166, 10, 'F')
pdf.set_font('Helvetica', 'I', 7)
pdf.set_text_color(*pdf.muted)
pdf.cell(0, 10, '   "Prototype the future. Build what matters."', align='C', new_x='LMARGIN', new_y='NEXT')

# ===== SAVE =====
os.makedirs(OUTPUT_DIR, exist_ok=True)
pdf.output(OUTPUT_PATH)
print(f'PDF saved to: {OUTPUT_PATH}')
print(f'Size: {os.path.getsize(OUTPUT_PATH)} bytes')
print(f'Pages: {pdf.pages_count}')
