"""Optional: rebuilds assets/documents/resume.pdf. Needs: pip install reportlab. Edit the text below, then run: python tools/build_resume.py"""
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors
NAVY=colors.HexColor("#0b1526"); GOLD=colors.HexColor("#a8873a"); GREY=colors.HexColor("#333b4a")
B=ParagraphStyle("b",fontName="Helvetica",fontSize=9.4,leading=13,textColor=GREY)
H=ParagraphStyle("h",fontName="Helvetica-Bold",fontSize=10,leading=13,textColor=NAVY,spaceBefore=9,spaceAfter=2)
SUB=ParagraphStyle("s",parent=B,fontName="Helvetica-Bold",textColor=NAVY)
BL=ParagraphStyle("bl",parent=B,leftIndent=11,bulletIndent=1)
def sec(t): return [Paragraph(t.upper(),H),HRFlowable(width="100%",thickness=1,color=GOLD,spaceAfter=4)]
def link(u,t): return f'<a href="{u}" color="#a8873a"><u>{t}</u></a>'
s=[]
s.append(Table([[Paragraph('<font color="white" size="21"><b>John Yuan O. David</b></font>',ParagraphStyle('n',parent=B,leading=26))],
 [Paragraph('<font color="#d9bf82" size="11">Administrative Virtual Assistant (Aspiring)</font>',B)],
 [Paragraph('<font color="white" size="8.8">johnyuandavid.va@gmail.com &nbsp;|&nbsp; Naga City, Philippines &nbsp;|&nbsp; Open to remote work &nbsp;|&nbsp; '
  +link("https://www.linkedin.com/in/johnyuan-david","LinkedIn").replace("#a8873a","#d9bf82")+' &nbsp;|&nbsp; '
  +link("https://youtu.be/VylCfVjgjXs","Video Introduction").replace("#a8873a","#d9bf82")+' &nbsp;|&nbsp; '
  +link("https://docs.google.com/presentation/d/1e3tD4FrydoTaOMrGEtmH9FneYkjxXdxbRZLzM71yr84/edit?usp=drive_link","Portfolio").replace("#a8873a","#d9bf82")+'</font>',B)]],
 colWidths=[7.3*72],style=TableStyle([("BACKGROUND",(0,0),(-1,-1),NAVY),("LEFTPADDING",(0,0),(-1,-1),16),("TOPPADDING",(0,0),(0,0),14),("BOTTOMPADDING",(0,-1),(-1,-1),13)])))
s+=sec("Professional Summary")+[Paragraph("Detail-oriented aspiring Virtual Assistant interested in administrative and remote support. Skilled in organization, communication, scheduling, document management, and digital tools.",B)]
s+=sec("Key Skills")+[Paragraph("Calendar Management &nbsp;|&nbsp; Email Correspondence &nbsp;|&nbsp; Data Entry &nbsp;|&nbsp; Time Management &nbsp;|&nbsp; Attention to Detail &nbsp;|&nbsp; Proactive Communication",B)]
s+=sec("Tech Proficiency")
for k,v in [("AI Tools","ChatGPT, Grammarly, Canva AI"),("Productivity","Google Workspace, Microsoft 365 (Word, Excel, PowerPoint)"),("Communication","Zoom, Google Meet, Slack, Outlook, Microsoft Teams"),("Project Management","Notion, Trello"),("Design / Social Media","Canva")]:
    s.append(Paragraph(f"<b>{k}:</b> {v}",B))
s+=sec("Education")+[Paragraph("General Academic Strand, 2024–2026",SUB),Paragraph("Naga City School of Arts and Trades, Naga City, Philippines. Graduated 2026",B),
 Paragraph("Academic Honors: Consistent Honored Student 2024–2026, average over 90%",B),Paragraph("Relevant Coursework: Professional Communication, Data Entry, Organizational Management",B)]
s+=sec("Relevant Experience")+[Paragraph("Co-leader, Academic Research Group, Naga City School of Arts and Trades &nbsp;<font color='#a8873a'>January 2024 – April 2024</font>",SUB),
 Paragraph("Collaborated with 7 team members to complete the research project and present the findings successfully.",BL,bulletText="•"),Spacer(1,4),
 Paragraph("Project Leader / Manager, School Entrepreneurship Project &nbsp;<font color='#a8873a'>2025–2026</font>",SUB),
 Paragraph("Monitored customer demand and adapted selling activities based on the team's observations.",BL,bulletText="•")]
s+=sec("Professional Development")+[Paragraph("Google Workspace: Features and Applications, Alison, 2026",BL,bulletText="•"),Paragraph("Virtual Assistant Training, Alison, 2026",BL,bulletText="•")]
s+=sec("Remote Work Readiness")
for k,v in [("Internet","Primary PLDT Fiber 50 Mbps; backup Globe mobile data hotspot"),("Power backup","No dedicated laptop power backup currently available"),("Equipment","Personal laptop (Intel Core i3), K9 handheld microphone, laptop built-in camera"),("Availability","Flexible schedule; available for US/UK/AU time zones; open to graveyard shift")]:
    s.append(Paragraph(f"<b>{k}:</b> {v}",B))
s+=sec("Languages")+[Paragraph("English: C1 Advanced (EF SET Certificate, 70/100, awarded 31 Aug 2026) &nbsp;|&nbsp; Filipino: Native / Fluent",B)]
d=SimpleDocTemplate("assets/documents/resume.pdf",pagesize=letter,leftMargin=36,rightMargin=36,topMargin=30,bottomMargin=28,title="John Yuan O. David - Resume",author="John Yuan O. David")
d.build(s)
