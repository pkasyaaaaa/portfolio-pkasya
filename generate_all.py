import re

with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

head_nav_match = re.search(r'(<!DOCTYPE html>.*?</nav>)', content, re.DOTALL)
head_nav = head_nav_match.group(1)

footer_end_match = re.search(r'(<footer id="contact">.*</html>)', content, re.DOTALL)
footer_end = footer_end_match.group(1)

head_nav = head_nav.replace('<li><a href="#work">Work</a></li>', '<li><a href="index.html#work">← Back</a></li>')
head_nav = re.sub(r'<li><a href="#(stack|about|contact)">.*?</a></li>', '', head_nav)

def create_page(filename, num_label, title, desc, tags, images, about_text):
    img_html = ""
    for img in images:
        img_html += f'''
      <div class="reveal" style="flex:1; min-width:300px; background:var(--card); border:1px solid var(--border); border-radius:20px; overflow:hidden; padding:2rem; display:flex; justify-content:center; align-items:center;">
        <img src="images/{img}" alt="{title} Screenshot" style="max-width:100%; height:auto; border-radius:12px; border:1px solid var(--border);">
      </div>'''

    tags_html = "".join([f'<span class="tag">{t}</span>' for t in tags])

    project_content = f"""
<section id="project-hero" style="min-height:40vh; padding-top:12rem; align-items:flex-start;">
  <div class="container">
    <div class="hero-label reveal">{num_label}</div>
    <h1 class="reveal" style="font-size: clamp(2.5rem, 6vw, 4.5rem); margin-bottom:1.5rem;">{title}</h1>
    <p class="hero-sub reveal" style="max-width:800px; margin-bottom:1.5rem;">{desc}</p>
    <div class="tags reveal" style="margin-bottom:2rem;">
      {tags_html}
    </div>
  </div>
</section>

<section id="project-gallery" style="min-height:auto; padding:2rem 2rem 5rem;">
  <div class="container">
    <div style="display:flex; flex-wrap:wrap; gap:2rem; justify-content:center;">
      {img_html}
    </div>
    
    <div class="reveal" style="margin-top:5rem; max-width:800px;">
      <h2 style="font-size:2.5rem; margin-bottom:1.5rem;">About the Project</h2>
      <p style="color:var(--muted); font-size:1.1rem; line-height:1.8; margin-bottom:1.5rem;">
        {about_text}
      </p>
    </div>
  </div>
</section>
"""
    new_file_content = head_nav + "\\n" + project_content + "\\n" + footer_end
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(new_file_content)

# Chatbot
create_page(
    'chatbot.html',
    '01 / Production · AI Integration',
    'Embeddable AI Chatbot Widget',
    'Built the frontend interface for an embeddable AI chatbot widget designed to integrate into corporate websites.',
    ['React', 'TypeScript', 'Vite'],
    ['chatbot.png', 'chatbot2.png'],
    'Provides a clean, responsive chat experience connected to an external AI backend — packaged as a self-contained widget using Vite. Designed to be easily embedded and customizable for various corporate environments.'
)

# KrypitalX
create_page(
    'krypital.html',
    '02 / Production · Enterprise Platform',
    'KrypitalX',
    'Full enterprise-grade crypto brokerage & trading platform built from scratch.',
    ['React (TypeScript)', 'Go (Golang)', 'PostgreSQL', 'Redis', 'WebSocket', 'Keycloak', 'Docker', 'MinIO', 'AWS Rekognition'],
    ['krypitalX.png'],
    'Features real-time order book aggregation from multiple liquidity providers (Binance, Kraken, Gate.io) via WebSocket, a spread pricing engine with admin markup layers, KYC/KYB with Google Vision AI OCR & AWS Rekognition, OTC trading, compliance/AML engine, and a full admin dashboard.'
)

# aiLeadgen
create_page(
    'aileadgen.html',
    '03 / Production · SaaS Platform',
    'aiLeadgen',
    'Lead generation & prospecting platform built in collaboration with a cross-functional team.',
    ['React 18', 'Node.js', 'PostgreSQL', 'Keycloak / MFA', 'Stripe', 'AWS S3', 'Docker'],
    ['aileadgen.png'],
    'Contributed to frontend development — prospect discovery, market analysis views, workspace management, and subscription-based access flows. Integrated Stripe billing and Keycloak MFA/RBAC authentication for secure and seamless user experience.'
)

print("Pages created")
