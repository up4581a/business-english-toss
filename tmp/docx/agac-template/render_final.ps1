$ErrorActionPreference = 'Stop'
$docxPath = 'C:\Users\bhsn5\Projects\앱인토스\인지장애와_노인의_지속적인_인권_행사_국문번역본.docx'
$pdfPath = 'C:\Users\bhsn5\Projects\앱인토스\tmp\docx\agac-template\final-render.pdf'
$word = New-Object -ComObject Word.Application
$word.Visible = $false
$word.DisplayAlerts = 0
$document = $null
try {
    $document = $word.Documents.Open($docxPath, $false, $false)
    $null = $document.Fields.Update()
    foreach ($section in $document.Sections) {
        foreach ($header in $section.Headers) {
            $null = $header.Range.Fields.Update()
        }
        foreach ($footer in $section.Footers) {
            $null = $footer.Range.Fields.Update()
        }
    }
    $document.Save()
    $document.ExportAsFixedFormat($pdfPath, 17)
}
finally {
    if ($null -ne $document) {
        try { $document.Close($false) } catch { }
    }
    try { $word.Quit() } catch { }
}
Get-Item -LiteralPath $pdfPath | Select-Object FullName, Length, LastWriteTime
