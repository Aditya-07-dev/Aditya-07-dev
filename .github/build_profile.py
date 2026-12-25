"""Build the original Arctic Blue vector panels and GitHub-compatible README."""
from pathlib import Path
from html import escape
from urllib.parse import urlencode
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / 'assets'
ASSETS.mkdir(exist_ok=True)
NAVY = '#081421'
PANEL = '#0D2033'
ICE = '#A5E4FF'
BLUE = '#38BDF8'
MUTED = '#9EB4C9'
WHITE = '#EDF7FF'

def text(x, y, content, size=20, color=WHITE, weight=400, extra=''):
    return f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" font-weight="{weight}" {extra}>{escape(content)}</text>'

def rect(x, y, w, h, fill=PANEL, radius=16, stroke='#203A51'):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}" fill="{fill}" stroke="{stroke}"/>'

def svg(name, height, content, width=960):
    data = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img">
<title>{escape(name.replace('-', ' ').title())}</title>
<defs><linearGradient id="g"><stop stop-color="#38BDF8"/><stop offset="1" stop-color="#A5E4FF"/></linearGradient><radialGradient id="glow"><stop stop-color="#16496A" stop-opacity=".7"/><stop offset="1" stop-color="#081421" stop-opacity="0"/></radialGradient></defs>
<g font-family="Segoe UI, Arial, sans-serif">{content}</g></svg>'''
    (ASSETS / f'{name}.svg').write_text(data, encoding='utf-8')

def heading(name, title, label):
    svg(name, 112, rect(1,1,958,110) + text(480,47,title,28,WHITE,600,'text-anchor="middle"') + text(480,74,label,12,ICE,500,'text-anchor="middle" letter-spacing="2"') + '<path d="M456 92h48" stroke="#38BDF8" stroke-width="2"/>')

svg('name-heading',140,(ROOT / '.github' / 'fonts' / 'name-fragment.svg').read_text(encoding='utf-8'),800)

for name,label,fill in [
    ('explore','EXPLORE CAMPUSCARE','#197EAD'),
    ('connect','LET’S CONNECT',PANEL),
    ('source','VIEW SOURCE',PANEL),
    ('demo','OPEN LIVE DEMO','#197EAD'),
]:
    svg('button-'+name,54,rect(1,1,238,52,fill,9,'#28536D') + text(120,33,label,15,WHITE,600,'text-anchor="middle" letter-spacing="1"'),240)

for values in [
    ('about-heading','The person behind the code','CURIOUS MIND · PRACTICAL BUILDER'),
    ('skills-heading','My development toolkit','LANGUAGES · DATABASES · CLOUD · TOOLS'),
    ('activity-heading','A little progress, every day','LIVE GITHUB ACTIVITY'),
    ('social-heading','Find me around the web','LET’S CONNECT'),
]: heading(*values)

svg('education', 304,
    rect(1,1,958,302) + text(34,43,'Learning with purpose',28,WHITE,650) + text(35,69,'EDUCATION & FOUNDATIONS',11,ICE,500,'letter-spacing="2"') +
    '<path d="M57 119V245" stroke="#28536D" stroke-width="3"/><circle cx="57" cy="123" r="8" fill="#38BDF8"/><circle cx="57" cy="231" r="8" fill="#A5E4FF"/>' +
    text(88,122,'B.Tech · Computer Science & Engineering',24,WHITE,600) +
    text(88,151,'IIMT College of Engineering · Greater Noida',18,MUTED) +
    text(88,178,'Core branch · AKTU · Pursuing',16,ICE) +
    text(88,233,'Class XII',24,WHITE,600) + text(88,262,'Completed in 2024',18,MUTED))

svg('focus', 196,
    ''.join(rect(x,1,308,194) + text(x+23,39,label,11,ICE,600,'letter-spacing="1.5"') + text(x+23,87,title,25,WHITE,650) + text(x+23,120,a,16,MUTED) + text(x+23,145,b,16,MUTED) + f'<path d="M{x+24} 173h66" stroke="#38BDF8" stroke-width="3"/>'
    for x,label,title,a,b in [
        (1,'PRIMARY INTEREST','Frontend','Interfaces that connect','people with useful tools'),
        (326,'DEVELOPMENT','Software','Python, C and JavaScript','From logic to working apps'),
        (651,'PROJECT EXPERIENCE','Cloud','AWS serverless services','Built CampusCare')]))

project = rect(1,1,958,584) + '<ellipse cx="840" cy="95" rx="250" ry="180" fill="url(#glow)"/>'
project += text(36,42,'FEATURED BUILD',12,ICE,600,'letter-spacing="2"') + text(36,104,'CampusCare',48,WHITE,700)
project += text(37,140,'Campus complaints. Clear progress. Accountable resolution.',20,MUTED)
project += rect(660,34,261,34,'#123248',17) + text(677,56,'INDIVIDUAL ACADEMIC PROJECT',11,ICE,600)
for x,label in [(36,'Pending'),(335,'In Progress'),(634,'Resolved')]:
    project += rect(x,174,284,58,'#112A3F',12) + f'<circle cx="{x+23}" cy="203" r="5" fill="#38BDF8"/>' + text(x+40,210,label,19,WHITE,600)
project += text(37,275,'SYSTEM MAP',12,ICE,600,'letter-spacing="2"')
for x,label,desc in [(36,'Web frontend','HTML · CSS · JavaScript'),(335,'Python API','AWS Lambda'),(634,'Persistent data','Amazon DynamoDB')]:
    project += rect(x,299,284,96,'#0B1A2B',12) + text(x+20,335,label,23,WHITE,600) + text(x+20,365,desc,16,MUTED)
project += '<path d="M320 346h15m-6-5 6 5-6 5M619 346h15m-6-5 6 5-6 5" stroke="#38BDF8" fill="none" stroke-width="2"/>'
project += rect(36,417,882,57,'#10283B',12) + text(55,452,'Amazon Cognito',19,ICE,600) + text(260,452,'Sign-in · Admin roles · Student-specific access',18,MUTED)
project += text(37,519,'GitHub Pages frontend',17,WHITE,500) + text(365,519,'AWS Mumbai region',17,WHITE,500) + text(666,519,'CloudWatch monitoring',17,WHITE,500)
project += text(37,553,'Submit → Track → Resolve',15,ICE) + text(674,553,'Original architecture diagram',13,MUTED)
svg('campuscare',586,project)

experience = rect(1,1,958,316) + text(34,44,'Experience through building',28,WHITE,650) + text(35,71,'CAMPUSCARE · INDIVIDUAL ACADEMIC PROJECT',11,ICE,500,'letter-spacing="1.7"')
for x,y,icon,title,a,b in [
    (32,97,'UI','Frontend workflows','Dashboards, forms','and complaint tracking'),
    (493,97,'API','Backend integration','Python on AWS Lambda','with DynamoDB storage'),
    (32,205,'KEY','Access control','Cognito sign-in','and role-based permissions'),
    (493,205,'OPS','Deployment','GitHub Pages, CORS','and CloudWatch logs')]:
    experience += rect(x,y,435,87,'#0B1B2D',12) + rect(x+15,y+18,54,49,'#12324A',10) + text(x+42,y+48,icon,13,ICE,700,'text-anchor="middle"') + text(x+85,y+29,title,19,WHITE,600) + text(x+85,y+52,a,15,MUTED) + text(x+85,y+72,b,15,MUTED)
svg('experience',318,experience)

svg('footer',165,rect(1,1,958,163) + '<path d="M32 132C180 90 280 176 480 120S760 95 928 37" stroke="#255A78" fill="none"/><path d="M32 140C180 98 280 184 480 128S760 103 928 45" stroke="#13374F" fill="none"/>' + text(480,57,'Curiosity beyond the keyboard',25,WHITE,650,'text-anchor="middle"') + text(480,94,'FOOTBALL    ·    SINGING    ·    CREATIVE VISUALS',14,ICE,500,'text-anchor="middle" letter-spacing="2"') + text(480,135,'Always learning. Always building.',14,MUTED,400,'text-anchor="middle"'))

socials = [
 ('linkedin','in','LinkedIn','Aditya Tiwari','https://www.linkedin.com/in/aditya-tiwari-1a2433410/'),
 ('leetcode','LC','LeetCode','aditya-07-dev','https://leetcode.com/u/aditya-07-dev/'),
 ('codewars','CW','Codewars','Aditya-07-dev','https://www.codewars.com/users/Aditya-07-dev'),
 ('instagram','IG','Instagram','adityuhh_07','https://www.instagram.com/adityuhh_07/'),
 ('reddit','r','Reddit','Add-1305','https://www.reddit.com/user/Add-1305/'),
 ('pinterest','P','Pinterest','bhargavaaditya481','https://in.pinterest.com/bhargavaaditya481/'),
 ('x','X','X','TAditya_13','https://x.com/TAditya_13'),
 ('telegram','TG','Telegram','Freakindopefr','https://t.me/Freakindopefr'),
]
for name,icon,title,handle,url in socials:
    logo_root = ET.parse(ROOT / '.github' / 'brand-icons' / (name+'.svg')).getroot()
    logo_paths = ''.join('<path d="'+escape(e.attrib['d'],quote=True)+'"/>' for e in logo_root.iter() if e.tag.endswith('}path'))
    logo = f'<g transform="translate(24 29) scale(1.25)" fill="{ICE}">{logo_paths}</g>'
    svg('social-'+name,90,rect(1,1,298,88) + rect(14,18,50,52,'#15364F',12) + logo + text(79,37,title,18,WHITE,650) + text(79,62,handle,13,MUTED) + text(272,32,'↗',18,ICE),300)

def image(src, alt, width=960):
    return f'<img src="{escape(src, quote=True)}" alt="{escape(alt, quote=True)}" width="{width}">'

def panel(name,alt):
    return '<p align="center">'+image('assets/'+name+'.svg',alt)+'</p>'

def button(name,label,url,width=220):
    return f'<a href="{url}">'+image('assets/button-'+name+'.svg',label,width)+'</a>'

gif='https://user-images.githubusercontent.com/74038190/240906093-9be4d344-6782-461a-b5a6-32a07bf7b34e.gif'
parts=['<p align="center">'+image(gif,'Animated opening banner selected by Aditya',800)+'</p>',
 '<!-- Optional cover is hidden to match the supplied README. -->',
 '<h1 align="center"><a href="https://linktr.ee/aditya_07">'+image('assets/name-heading.svg','Aditya Tiwari',720)+'</a></h1>',
 '<p align="center">'+image('https://readme-typing-svg.demolab.com?font=Fira+Code&weight=500&size=23&duration=3200&pause=1200&color=7DD3FC&center=true&vCenter=true&width=800&height=55&lines=Frontend+enthusiast;Software+development+student;Exploring+Amazon+AWS;Learning+through+real+projects','Frontend enthusiast · Software development student · Exploring Amazon AWS',800)+'</p>',
 '<p align="center"><b>From a useful idea to a working application</b><br>Computer Science student · Gorakhpur, India · Open to internship opportunities</p>',
 '<p align="center">'+button('explore','Explore CampusCare','https://aditya-07-dev.github.io/campuscare/')+'<br><br>'+button('connect','Let’s Connect','https://www.linkedin.com/in/aditya-tiwari-1a2433410/')+'</p>',
 panel('about-heading','The person behind the code · Curious mind · Practical builder'),
 '<p>I’m <b>Aditya</b>, pursuing a <b>B.Tech in Computer Science and Engineering</b> at <b>IIMT College of Engineering, Greater Noida</b>, affiliated with <b>AKTU</b>. I’m interested in frontend development and software development, and I’m gaining hands-on cloud experience through Amazon AWS.</p>',
 panel('focus','My interests · Frontend interfaces · Software development with Python, C and JavaScript · AWS serverless services · Built CampusCare'),
 panel('education','Education · B.Tech Computer Science and Engineering Core at IIMT College of Engineering, Greater Noida, affiliated with AKTU, pursuing · Class XII completed in 2024'),
 '<details><summary><b>Explore my academic foundations</b></summary><ul><li><b>Data structures and algorithms</b> · Linked lists, stacks, queues, searching, sorting and recursion</li><li><b>Programming</b> · Python functions and control flow · C arrays, matrices and algorithms</li><li><b>Computer organization</b> · Addressing modes, bus systems and Booth’s algorithm</li><li><b>Discrete mathematics</b> · Relations, lattices and Hasse diagrams</li><li><b>Engineering coursework</b> · Mathematics, physics, electrical engineering and environment studies</li></ul></details>',
 panel('skills-heading','My development toolkit · Languages · Databases · Cloud · Tools'),
 '<h3 align="center">Languages and frontend</h3><p align="center">'+image('https://skillicons.dev/icons?i=python,c,js,php,html,css&theme=dark&perline=6','Python · C · JavaScript · PHP · HTML · CSS',420)+'</p>',
 '<p align="center">Python &nbsp; · &nbsp; C &nbsp; · &nbsp; JavaScript &nbsp; · &nbsp; PHP &nbsp; · &nbsp; HTML &nbsp; · &nbsp; CSS</p>',
 '<h3 align="center">Databases and cloud</h3><p align="center">'+image('https://skillicons.dev/icons?i=mysql,dynamodb,aws&theme=dark&perline=3','MySQL · Amazon DynamoDB · AWS',210)+'</p><p align="center">MySQL · DynamoDB · AWS Lambda · Amazon Cognito · IAM · CloudWatch</p>',
 '<h3 align="center">Tools I work with</h3><p align="center">'+image('https://skillicons.dev/icons?i=git,github,vscode&theme=dark&perline=3','Git · GitHub · VS Code',210)+'</p><p align="center">Git · GitHub · VS Code · Antigravity · GitHub Pages</p>',
 '<details><summary><b>Skill depth and what I’m exploring</b></summary><ul><li><b>Python</b> · Intermediate</li><li><b>C</b> · Basic to intermediate</li><li><b>HTML and CSS</b> · Frontend knowledge</li><li><b>JavaScript and SQL</b> · Fundamentals, DOM manipulation and database basics</li><li><b>Cloud</b> · Practical AWS experience through CampusCare</li><li><b>Additional exposure</b> · Node.js and jsdom</li><li><b>Learning interests</b> · Java, cloud computing and AI-assisted software development</li></ul></details>',
 '<h2 align="center">From campus problem to cloud project</h2>',
 panel('campuscare','CampusCare · Student complaint management · Pending to In Progress to Resolved · GitHub Pages web frontend connects to a Python AWS Lambda API and DynamoDB · Cognito sign-in and access control · CloudWatch logs'),
 '<p><b>CampusCare</b> is my individual academic project for replacing manual college complaint registers with a digital workflow. Students submit and track issues while administrators manage tickets, view category analytics and record resolution remarks.</p>',
 '<p align="center">'+button('source','View Source','https://github.com/aditya-07-dev/campuscare',200)+'&nbsp;&nbsp;'+button('demo','Open Live Demo','https://aditya-07-dev.github.io/campuscare/',200)+'</p>',
 '<details><summary><b>Inside the build</b></summary><ul><li><b>Student experience</b> · Categorized complaints, location and priority, personal history, status timelines and admin remarks</li><li><b>Admin experience</b> · Search, status filters, aggregate statistics and category breakdowns</li><li><b>Access control</b> · Cognito authentication, server-side token validation, admin role checks and complaint ownership checks</li><li><b>Data integrity</b> · Input validation, protected admin fields and forward-only status changes</li><li><b>Deployment</b> · GitHub Pages frontend · AWS backend in Mumbai · CloudWatch runtime logs</li><li><b>Planned next steps</b> · Photo attachments, email notifications, college-domain signup and department routing</li></ul><p><b>Developed by</b> · Aditya Tiwari<br><b>Academic supervision</b> · Mr. Himanshu Gautam, Assistant Professor, CSE, IIMT College of Engineering</p></details>',
 panel('experience','Hands-on experience through the CampusCare individual academic project · Frontend dashboards and forms · Python AWS Lambda and DynamoDB integration · Cognito access control · GitHub Pages and CloudWatch deployment'),
 '<p>I’m developing my experience through academic projects and independent development. I’m interested in internships where I can contribute to frontend or software development while learning from practical engineering work.</p>',
 panel('activity-heading','A little progress, every day · Live GitHub activity')]

stats='https://github-stats-extended.vercel.app/api?'+urlencode(dict(username='Aditya-07-dev',show_icons='true',hide_rank='true',include_all_commits='true',hide='contribs',card_width=440,bg_color='081421',title_color='A5E4FF',text_color='CBD5E1',icon_color='38BDF8',border_color='203A51',border_radius=16,custom_title='GitHub Stats'))
langs='https://github-stats-extended.vercel.app/api/top-langs/?'+urlencode(dict(username='Aditya-07-dev',layout='donut',langs_count=6,bg_color='081421',title_color='A5E4FF',text_color='CBD5E1',border_color='203A51',border_radius=16,card_width=440))
streak='https://streak-stats.demolab.com/?'+urlencode(dict(user='Aditya-07-dev',background='081421',border='203A51',stroke='203A51',ring='A5E4FF',fire='38BDF8',currStreakNum='EDF7FF',sideNums='EDF7FF',currStreakLabel='A5E4FF',sideLabels='CBD5E1',dates='9EB4C9',border_radius=16))
graph='https://github-readme-activity-graph.ashutosh-dwivedi0710.workers.dev/graph?'+urlencode(dict(username='Aditya-07-dev',bg_color='081421',color='CBD5E1',title_color='A5E4FF',line='38BDF8',point='E0F2FE',area='true',area_color='164E63',hide_border='true',radius=16,height=300,custom_title='Contribution Activity'))
parts += ['<p align="center">'+image(stats,'Live GitHub statistics',440)+' '+image(langs,'Language distribution in public repositories',440)+'</p>',
 '<p align="center">'+image(streak,'Current GitHub streak, longest streak and total contributions',650)+'</p>',
 '<p align="center">'+image(graph,'GitHub contribution activity over the last 31 days')+'</p>',
 '<p align="center"><sub>Language charts reflect repository code, not proficiency. <a href="https://github.com/Aditya-07-dev?tab=overview">View my activity on GitHub ↗</a></sub></p>',
 panel('social-heading','Find me around the web · Let’s connect')]
for start in [0,4]:
    parts.append('<p align="center">'+'\n'.join(f'<a href="{url}">'+image('assets/social-'+name+'.svg',title+' · '+handle,200)+'</a>' for name,icon,title,handle,url in socials[start:start+4])+'</p>')
parts += [panel('footer','Beyond the keyboard · Football · Singing · Creative visuals · Always learning, always building'),'<p align="center"><sub>I’ve also participated in a college singing competition.</sub></p>']
readme='\n\n'.join(parts)+'\n'
(ROOT/'README.md').write_text(readme,encoding='utf-8')
preview='''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Aditya Tiwari · Arctic Blue Profile Preview</title><style>body{margin:0;background:#0d1117;color:#d7e3ef;font:16px/1.6 -apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif}main{max-width:960px;margin:32px auto;padding:32px;border:1px solid #253548;border-radius:12px}img{max-width:100%;height:auto;vertical-align:middle}p{margin:20px 0}h1,h2,h3{color:#eaf6ff}h2{margin-top:36px}a{color:#7dd3fc;text-decoration:none}a:hover{text-decoration:underline}details{border:1px solid #253548;border-radius:10px;padding:14px 18px;margin:20px 0}summary{cursor:pointer;color:#a5e4ff}li{margin:7px 0}sub{font-size:12px}aside{text-align:center;color:#91a4b7;font-size:12px;margin:16px}@media(max-width:600px){main{margin:0;padding:14px;border:0}body{font-size:15px}}</style><aside>Local preview · GitHub controls the surrounding page theme</aside><main>'''+readme+'</main></html>'
(ROOT/'preview.html').write_text(preview,encoding='utf-8')
print(f'Built README, preview and {len(list(ASSETS.glob("*.svg")))} original SVG graphics')
