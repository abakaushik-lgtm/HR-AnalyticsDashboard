import os

def create_svg_dashboard_mockup(title, subtitle, kpis, filename):
    """
    Generates a dark glassmorphic SVG dashboard mockup preview.
    """
    svg_content = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 675" width="100%" height="100%">
  <defs>
    <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#0F172A"/>
      <stop offset="50%" stop-color="#1E1B4B"/>
      <stop offset="100%" stop-color="#0F172A"/>
    </linearGradient>
    <linearGradient id="headerGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#60A5FA"/>
      <stop offset="100%" stop-color="#A78BFA"/>
    </linearGradient>
    <linearGradient id="cardGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="rgba(30, 41, 59, 0.7)"/>
      <stop offset="100%" stop-color="rgba(15, 23, 42, 0.8)"/>
    </linearGradient>
    <filter id="blurFilter">
      <feGaussianBlur stdDeviation="10"/>
    </filter>
  </defs>

  <!-- Background -->
  <rect width="1200" height="675" fill="url(#bg)"/>

  <!-- Sidebar -->
  <rect x="0" y="0" width="220" height="675" fill="rgba(15, 23, 42, 0.85)" stroke="rgba(255,255,255,0.08)"/>
  <text x="20" y="40" fill="#60A5FA" font-family="Inter, sans-serif" font-size="16" font-weight="bold">HR INTELLIGENCE</text>
  
  <rect x="15" y="70" width="190" height="36" rx="8" fill="#3B82F6"/>
  <text x="35" y="93" fill="#FFF" font-family="Inter, sans-serif" font-size="13" font-weight="600">📊 Overview</text>
  
  <text x="35" y="145" fill="#94A3B8" font-family="Inter, sans-serif" font-size="13">👥 Demographics</text>
  <text x="35" y="190" fill="#94A3B8" font-family="Inter, sans-serif" font-size="13">⭐ Performance</text>
  <text x="35" y="235" fill="#94A3B8" font-family="Inter, sans-serif" font-size="13">🚨 Attrition &amp; ML</text>
  <text x="35" y="280" fill="#94A3B8" font-family="Inter, sans-serif" font-size="13">💰 Compensation</text>
  <text x="35" y="325" fill="#94A3B8" font-family="Inter, sans-serif" font-size="13">🎯 Recruitment</text>

  <!-- Header Banner -->
  <rect x="240" y="20" width="940" height="70" rx="12" fill="rgba(30, 41, 59, 0.6)" stroke="rgba(255,255,255,0.1)"/>
  <text x="260" y="50" fill="url(#headerGrad)" font-family="Inter, sans-serif" font-size="22" font-weight="800">{title}</text>
  <text x="260" y="72" fill="#94A3B8" font-family="Inter, sans-serif" font-size="13">{subtitle}</text>

  <!-- KPI Cards -->
  <g transform="translate(240, 105)">
"""

    card_width = 175
    gap = 16
    for i, (kpi_title, kpi_val, delta) in enumerate(kpis):
        x = i * (card_width + gap)
        svg_content += f"""
    <rect x="{x}" y="0" width="{card_width}" height="80" rx="12" fill="url(#cardGrad)" stroke="rgba(255,255,255,0.1)"/>
    <text x="{x + 14}" y="24" fill="#94A3B8" font-family="Inter, sans-serif" font-size="10" font-weight="bold">{kpi_title.upper()}</text>
    <text x="{x + 14}" y="52" fill="#F8FAFC" font-family="Inter, sans-serif" font-size="18" font-weight="bold">{kpi_val}</text>
    <text x="{x + 14}" y="70" fill="#10B981" font-family="Inter, sans-serif" font-size="10">{delta}</text>
"""

    # Charts Grid Mockups
    svg_content += """
  </g>

  <!-- Chart Card 1 -->
  <rect x="240" y="205" width="460" height="210" rx="12" fill="url(#cardGrad)" stroke="rgba(255,255,255,0.1)"/>
  <text x="260" y="230" fill="#F8FAFC" font-family="Inter, sans-serif" font-size="14" font-weight="bold">Monthly Hiring vs Exit Dynamics</text>
  <path d="M 270 380 Q 340 310, 410 340 T 550 280 T 670 290" fill="none" stroke="#3B82F6" stroke-width="3"/>
  <path d="M 270 390 Q 340 370, 410 380 T 550 360 T 670 370" fill="none" stroke="#EF4444" stroke-width="3" stroke-dasharray="4,4"/>

  <!-- Chart Card 2 -->
  <rect x="720" y="205" width="460" height="210" rx="12" fill="url(#cardGrad)" stroke="rgba(255,255,255,0.1)"/>
  <text x="740" y="230" fill="#F8FAFC" font-family="Inter, sans-serif" font-size="14" font-weight="bold">Headcount by Department</text>
  <rect x="750" y="360" width="40" height="30" fill="#3B82F6" rx="4"/>
  <rect x="810" y="310" width="40" height="80" fill="#3B82F6" rx="4"/>
  <rect x="870" y="270" width="40" height="120" fill="#3B82F6" rx="4"/>
  <rect x="930" y="290" width="40" height="100" fill="#3B82F6" rx="4"/>
  <rect x="990" y="340" width="40" height="50" fill="#3B82F6" rx="4"/>

  <!-- Chart Card 3 -->
  <rect x="240" y="430" width="460" height="225" rx="12" fill="url(#cardGrad)" stroke="rgba(255,255,255,0.1)"/>
  <text x="260" y="455" fill="#F8FAFC" font-family="Inter, sans-serif" font-size="14" font-weight="bold">Salary Distribution &amp; Bands</text>
  <circle cx="470" cy="540" r="60" fill="none" stroke="#8B5CF6" stroke-width="20" stroke-dasharray="250 100"/>
  <circle cx="470" cy="540" r="60" fill="none" stroke="#3B82F6" stroke-width="20" stroke-dasharray="100 250"/>

  <!-- Chart Card 4 -->
  <rect x="720" y="430" width="460" height="225" rx="12" fill="url(#cardGrad)" stroke="rgba(255,255,255,0.1)"/>
  <text x="740" y="455" fill="#F8FAFC" font-family="Inter, sans-serif" font-size="14" font-weight="bold">Manager Performance Matrix</text>
  <rect x="740" y="480" width="420" height="25" fill="rgba(255,255,255,0.05)" rx="4"/>
  <text x="750" y="497" fill="#94A3B8" font-family="Inter, sans-serif" font-size="11">Manager Name | Department | Attrition % | Rating</text>
  <rect x="740" y="515" width="420" height="25" fill="rgba(255,255,255,0.02)" rx="4"/>
  <text x="750" y="532" fill="#F8FAFC" font-family="Inter, sans-serif" font-size="11">Sarah Connor | Engineering | 6.2% | 4.8 / 5.0</text>
  <rect x="740" y="550" width="420" height="25" fill="rgba(255,255,255,0.02)" rx="4"/>
  <text x="750" y="567" fill="#F8FAFC" font-family="Inter, sans-serif" font-size="11">Jordan Belfort | Sales | 24.1% | 3.2 / 5.0</text>
</svg>
"""

    with open(filename, "w", encoding="utf-8") as f:
        f.write(svg_content)

def generate_all_mockups():
    os.makedirs("dashboard_images", exist_ok=True)
    
    mockups = [
        ("Executive Overview", "High-Level Headcount, Hiring Trends & Attrition Overview",
         [("Total Headcount", "15,000", "Active: 10,351"), ("Attrition Rate", "30.99%", "Exits: 4,649"), ("Avg Base Salary", "$127,472", "Annual Comp"), ("Avg Performance", "2.72 / 5.0", "Rating Index"), ("Promotion Rate", "8.57%", "Career Growth")],
         "dashboard_images/executive_overview.svg"),
         
        ("Employee Demographics", "Workforce Gender Diversity, Age Pyramid & Location Breakdown",
         [("Gender Diversity", "45% Women", "Target: 50%"), ("Average Age", "36.2 Yrs", "Gen-Z & Millennial"), ("Geographic Hubs", "10 Cities", "Global Offices"), ("Remote Ratio", "30% Remote", "50% Hybrid"), ("Education Level", "55% Bachelor", "30% Master")],
         "dashboard_images/employee_demographics.svg"),
         
        ("Attrition Analytics", "Turnover Drivers, Overtime Risk & ML Prediction Model",
         [("Annual Attrition", "30.99%", "High Risk Flag"), ("Overtime Risk", ">50 hrs/yr", "28.4% Exit Prob"), ("Low Satisfaction", "64% Exits", "Rating <= 2"), ("1st 18 Months", "42% Exits", "Early Turnover"), ("ML Model AUC", "0.942 AUC", "XGBoost Classifier")],
         "dashboard_images/attrition_analytics.svg"),
         
        ("Recruitment Dashboard", "Cost per Hire, Channel Efficiency & Recruitment Funnel",
         [("Total Hiring Cost", "$71.0M", "Total Spend"), ("Avg Cost per Hire", "$4,733", "Target: <$5k"), ("Referral Retention", "88.4%", "Top Channel"), ("Agency Cost", "$11,800", "High Expenditure"), ("Time to Fill", "28 Days", "Avg Pipeline")],
         "dashboard_images/recruitment_dashboard.svg"),
         
        ("Compensation Analytics", "Salary Bands, Payroll Distribution & Bonus Alignment",
         [("Total Payroll", "$1.91B", "Annual Expenditure"), ("Avg Base Salary", "$127,472", "Market Competitive"), ("Avg Annual Bonus", "$19,075", "Merit Bonus"), ("Overtime Cost", "$4.2M Leak", "Unoptimized"), ("Salary Band Ceiling", "12% Senior", "Progression Need")],
         "dashboard_images/compensation_analytics.svg"),
         
        ("Performance Analytics", "Rating Distribution, Training Impact & Manager Scorecard",
         [("Avg Rating", "2.72 / 5.0", "Meets Expectations"), ("Top Performers", "18.2%", "Rating 4 or 5"), ("Training Hours", "35 Hrs/Yr", "Skills Growth"), ("Manager Spread", "4.1% - 27%", "Turnover Range"), ("Promotion Rate", "8.57%", "Annual Growth")],
         "dashboard_images/performance_analytics.svg")
    ]

    for title, sub, kpis, fname in mockups:
        create_svg_dashboard_mockup(title, sub, kpis, fname)
        print(f"Generated dashboard mockup: {fname}")

if __name__ == "__main__":
    generate_all_mockups()
