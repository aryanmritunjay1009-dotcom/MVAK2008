import os
import glob
import urllib.parse

def generate_html(folder_path, board_name, class_name, pdf_files):
    # Sort pdf_files alphabetically to maintain order
    pdf_files.sort()
    
    html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{class_name} {board_name} Notes | MVAK</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@500;600;700&family=Manrope:wght@400;500;600;700;800&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="../../../css/style.css?v=20260502f">
  <link rel="icon" type="image/png" href="../../../images/favicon.png">
  <style>
    .pdf-icon {{
      font-size: 2.5rem;
      margin-bottom: 1rem;
    }}
    .notes-header {{
      text-align: center;
      margin-bottom: 3rem;
    }}
    .empty-state {{
      text-align: center;
      padding: 3rem;
      background: var(--surface);
      border-radius: var(--radius);
      border: 1px solid var(--border);
      grid-column: 1 / -1;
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

        <div class="dashboard-grid">
"""

    if len(pdf_files) > 0:
        for file in pdf_files:
            file_url = urllib.parse.quote(file)
            file_display = file.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
            html_content += f"""          <article class="dashboard-card" style="text-align: center; display: flex; flex-direction: column; align-items: center;">
            <svg class="pdf-icon" viewBox="0 0 24 24" fill="none" stroke="var(--primary)" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="width: 44px; height: 44px; margin-bottom: 1rem;"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"></path><polyline points="14 2 14 8 20 8"></polyline><line x1="16" y1="13" x2="8" y2="13"></line><line x1="16" y1="17" x2="8" y2="17"></line><polyline points="10 9 9 9 8 9"></polyline></svg>
            <h3 style="word-break: break-all; font-size: 1.125rem; margin-bottom: 1.5rem; flex-grow: 1;">{file_display}</h3>
            <a class="btn btn-primary" href="{file_url}" target="_blank" style="width: 100%;">View PDF</a>
          </article>
"""
    else:
        html_content += """          <div class="empty-state">
            <h3>No Notes Available</h3>
            <p style="margin-top: 0.5rem; opacity: 0.8;">Notes for this subject haven't been uploaded yet. Please check back later.</p>
          </div>
"""

    html_content += """        </div>
      </section>
    </div>
  </main>
  
  <footer class="site-footer" style="margin-top: 4rem;">
    <div class="container footer-grid">
      <p>&copy; 2008-2026 MAA VIDYADAYINI ADHAYAN KENDRA, Patna. All Rights Reserved.</p>
      <p class="footer-credit"><span>Designed, Developed &amp; Managed By</span><span class="developer-signature" aria-label="MRITUNJAY ARYAN"><span aria-hidden="true">MRITUNJAY ARYAN</span></span></p>
    </div>
  </footer>

  <script src="../../../js/script.js?v=20260502f"></script>
</body>
</html>
"""
    return html_content

def process_notes_directory(base_dir):
    notes_dir = os.path.join(base_dir, 'notes')
    if not os.path.exists(notes_dir):
        print(f"Directory {notes_dir} does not exist.")
        return

    # Find all board directories e.g., notes/class-6/cbse
    for class_folder in os.listdir(notes_dir):
        class_path = os.path.join(notes_dir, class_folder)
        if not os.path.isdir(class_path) or not class_folder.startswith('class-'):
            continue
            
        class_name_formatted = class_folder.replace('-', ' ').title()

        for board_folder in os.listdir(class_path):
            board_path = os.path.join(class_path, board_folder)
            if not os.path.isdir(board_path):
                continue

            board_name_formatted = board_folder.upper()

            # Find all pdfs
            pdf_files = [f for f in os.listdir(board_path) if f.lower().endswith('.pdf')]
            
            # Generate HTML
            html = generate_html(board_path, board_name_formatted, class_name_formatted, pdf_files)
            
            # Write to index.html
            index_html_path = os.path.join(board_path, 'index.html')
            with open(index_html_path, 'w', encoding='utf-8') as f:
                f.write(html)
            print(f"Generated {index_html_path} with {len(pdf_files)} PDFs.")

            # Remove index.php if it exists
            index_php_path = os.path.join(board_path, 'index.php')
            if os.path.exists(index_php_path):
                os.remove(index_php_path)
                print(f"Removed {index_php_path}")

if __name__ == '__main__':
    base_dir = os.getcwd()
    process_notes_directory(base_dir)
