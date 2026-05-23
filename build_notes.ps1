$baseDir = Get-Location
$notesDir = Join-Path $baseDir "notes"

if (-Not (Test-Path $notesDir)) {
    Write-Host "Directory $notesDir does not exist."
    exit
}

$classFolders = Get-ChildItem -Path $notesDir -Directory | Where-Object { $_.Name -like "class-*" }

foreach ($classFolder in $classFolders) {
    $classNameFormatted = $classFolder.Name -replace "-", " "
    $classNameFormatted = (Get-Culture).TextInfo.ToTitleCase($classNameFormatted)

    $boardFolders = Get-ChildItem -Path $classFolder.FullName -Directory

    foreach ($boardFolder in $boardFolders) {
        $boardNameFormatted = $boardFolder.Name.ToUpper()
        
        $pdfFiles = Get-ChildItem -Path $boardFolder.FullName -Filter "*.pdf" | Sort-Object Name
        
        $htmlContent = @"
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>$classNameFormatted $boardNameFormatted Notes | MVAK</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@500;600;700&family=Manrope:wght@400;500;600;700;800&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="../../../css/style.css?v=20260502f">
  <link rel="icon" type="image/png" href="../../../images/favicon.png">
  <style>
    .pdf-icon { font-size: 2.5rem; margin-bottom: 1rem; }
    .notes-header { text-align: center; margin-bottom: 3rem; }
    .empty-state { text-align: center; padding: 3rem; background: var(--surface); border-radius: var(--radius); border: 1px solid var(--border); grid-column: 1 / -1; }
  </style>
</head>
<body>
  <main class="dashboard-page">
    <div class="container">
      <a class="back-link" href="../../../student-dashboard.html">Back to Dashboard</a>
      <section class="dashboard-shell reveal is-visible" style="margin-top: 2rem;">
        <div class="notes-header">
          <p class="eyebrow">Study Materials</p>
          <h1 id="classNameTitle">$classNameFormatted ($boardNameFormatted) Notes</h1>
          <p>Download your PDF notes and study materials below.</p>
        </div>
        <div class="dashboard-grid">
"@

        if ($pdfFiles.Count -gt 0) {
            foreach ($pdf in $pdfFiles) {
                $fileUrl = [uri]::EscapeDataString($pdf.Name)
                $fileDisplay = $pdf.Name -replace "&", "&amp;" -replace "<", "&lt;" -replace ">", "&gt;"
                $htmlContent += @"
          <article class="dashboard-card" style="text-align: center; display: flex; flex-direction: column; align-items: center;">
            <svg class="pdf-icon" viewBox="0 0 24 24" fill="none" stroke="var(--primary)" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="width: 44px; height: 44px; margin-bottom: 1rem;"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"></path><polyline points="14 2 14 8 20 8"></polyline><line x1="16" y1="13" x2="8" y2="13"></line><line x1="16" y1="17" x2="8" y2="17"></line><polyline points="10 9 9 9 8 9"></polyline></svg>
            <h3 style="word-break: break-all; font-size: 1.125rem; margin-bottom: 1.5rem; flex-grow: 1;">$fileDisplay</h3>
            <a class="btn btn-primary" href="$fileUrl" target="_blank" style="width: 100%;">View PDF</a>
          </article>
"@
            }
        } else {
            $htmlContent += @"
          <div class="empty-state">
            <h3>No Notes Available</h3>
            <p style="margin-top: 0.5rem; opacity: 0.8;">Notes for this subject haven't been uploaded yet. Please check back later.</p>
          </div>
"@
        }

        $htmlContent += @"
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
  <script src="../../../js/script.js?v=20260502f"></script>
</body>
</html>
"@

        $indexHtmlPath = Join-Path $boardFolder.FullName "index.html"
        [System.IO.File]::WriteAllText($indexHtmlPath, $htmlContent, [System.Text.Encoding]::UTF8)
        Write-Host "Generated $indexHtmlPath with $($pdfFiles.Count) PDFs."
    }
}
Write-Host ""
Write-Host "========================================"
Write-Host "All notes processed successfully!"
Write-Host "========================================"
Write-Host ""
