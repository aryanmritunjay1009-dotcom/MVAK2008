import os
import shutil

base_dir = os.path.join(os.getcwd(), "notes")

classes = ['class-6', 'class-7', 'class-8', 'class-9', 'class-10']
boards = ['cbse', 'bseb']

html_template = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{class_name} {board_name} Notes | MVAK</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@500;600;700&family=Manrope:wght@400;500;600;700;800&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="../../../css/style.css?v=20260511a">
  <link rel="icon" type="image/png" href="../../../images/favicon.png">
  <style>
    .notes-header {{
      text-align: center;
      margin-bottom: 3rem;
    }}
  </style>
</head>
<body>
  <main class="dashboard-page">
    <div class="container">
      <a class="back-link" href="../../../student-dashboard.html">Back to Dashboard</a>
      
      <section class="dashboard-shell reveal is-visible" style="margin-top: 2rem;">
        <div class="notes-header">
          <p class="eyebrow">Study Materials</p>
          <h1 id="classNameTitle">{class_name} ({board_name}) Notes</h1>
          <p>Download your PDF notes and study materials below.</p>
        </div>

        <div class="dashboard-grid" id="notesGrid">
          <!-- The Notes will appear here automatically via JavaScript -->
        </div>
      </section>
    </div>
  </main>
  
  <footer class="site-footer" style="margin-top: 4rem;">
    <div class="container footer-grid">
      <p>&copy; 2008-2026 MAA VIDYADAYINI ADHAYAN KENDRA, Patna. All Rights Reserved.</p>
      <p class="footer-credit"><span>Designed, Developed &amp; Managed By</span><span class="developer-signature" aria-label="MRITUNJAY ARYAN"><span aria-hidden="true">MRITUNJAY ARYAN</span></span></p>
    </div>
  </footer>

  <script src="../../../js/script.js?v=20260511a"></script>
  <script>
    // TO ADD A NEW PDF NOTE:
    // 1. Upload your PDF file to this folder (e.g. Chapter 1.pdf)
    // 2. Add the exact file name inside the quotes below, followed by a comma.
    // Example:
    // const notesFiles = [
    //   "Chapter 1.pdf",
    //   "Chapter 2.pdf"
    // ];
    
    const notesFiles = [
{existing_files}
    ];

    const grid = document.getElementById('notesGrid');
    
    if (notesFiles.length > 0) {{
      notesFiles.forEach(function(file) {{
        const article = document.createElement('article');
        article.className = 'dashboard-card';
        article.style.cssText = 'text-align: center; display: flex; flex-direction: column; align-items: center; justify-content: space-between;';
        
        article.innerHTML = `
          <svg class="pdf-icon" viewBox="0 0 24 24" fill="none" stroke="var(--primary)" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="width: 44px; height: 44px; margin-bottom: 1rem;"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"></path><polyline points="14 2 14 8 20 8"></polyline><line x1="16" y1="13" x2="8" y2="13"></line><line x1="16" y1="17" x2="8" y2="17"></line><polyline points="10 9 9 9 8 9"></polyline></svg>
          <h3 style="word-break: break-word; font-size: 1.125rem; margin-bottom: 1.5rem;">${{file}}</h3>
          <a class="btn btn-primary" href="${{encodeURIComponent(file)}}" target="_blank" style="width: 100%; margin-top: auto;">Open PDF</a>
        `;
        grid.appendChild(article);
      }});
    }} else {{
      const emptyState = document.createElement('div');
      emptyState.style.cssText = 'grid-column: 1 / -1; text-align: center; padding: 3rem; background: var(--surface); border-radius: var(--radius); border: 1px solid var(--border);';
      emptyState.innerHTML = `
        <h3>No Notes Available</h3>
        <p style="margin-top: 0.5rem; opacity: 0.8;">Notes for this subject haven't been uploaded yet. Please check back later.</p>
      `;
      grid.appendChild(emptyState);
    }}
  </script>
</body>
</html>
"""

def process():
    if not os.path.exists(base_dir):
        os.makedirs(base_dir)

    for c in classes:
        c_path = os.path.join(base_dir, c)
        if not os.path.exists(c_path):
            os.makedirs(c_path)
        for b in boards:
            b_path = os.path.join(c_path, b)
            if not os.path.exists(b_path):
                os.makedirs(b_path)
            
            # Find existing PDF files to auto-populate the array
            pdf_files = []
            for item in os.listdir(b_path):
                if item.lower().endswith('.pdf'):
                    pdf_files.append(item)
            
            existing_files_str = ""
            if pdf_files:
                for f in pdf_files:
                    existing_files_str += f'      "{f}",\n'
            
            class_name = c.replace('-', ' ').title()
            board_name = b.upper()
            
            html = html_template.format(
                class_name=class_name,
                board_name=board_name,
                existing_files=existing_files_str.rstrip()
            )
            
            index_html = os.path.join(b_path, 'index.html')
            with open(index_html, 'w', encoding='utf-8') as f:
                f.write(html)
                
            index_php = os.path.join(b_path, 'index.php')
            if os.path.exists(index_php):
                os.remove(index_php)

if __name__ == '__main__':
    process()
    print("Done generating HTML files!")
