$ErrorActionPreference = 'Stop'
$workingPath = 'C:\Users\bhsn5\Projects\앱인토스\tmp\docx\agac-template\translation-intermediate.docx'
$savedPath = 'C:\Users\bhsn5\Projects\앱인토스\tmp\docx\agac-template\final-working.docx'
$docxPath = 'C:\Users\bhsn5\Projects\앱인토스\인지장애와_노인의_지속적인_인권_행사_국문번역본.docx'
$pdfPath = 'C:\Users\bhsn5\Projects\앱인토스\tmp\docx\agac-template\final-render.pdf'
$notes = [ordered]@{
    '[[FN1]]' = 'A/72/55, 부록.'
    '[[FN2]]' = 'A/HRC/51/27, 제33-37항 및 제62-68항.'
    '[[FN3]]' = 'A/81/177.'
}

$word = New-Object -ComObject Word.Application
$word.Visible = $false
$word.DisplayAlerts = 0
$document = $null
try {
    $document = $word.Documents.Open($workingPath, $false, $true, $false)
    foreach ($entry in $notes.GetEnumerator()) {
        $range = $document.Content
        $find = $range.Find
        $find.ClearFormatting()
        $find.Text = $entry.Key
        $find.Forward = $true
        $find.Wrap = 0
        $find.MatchWildcards = $false
        if (-not $find.Execute()) {
            throw ('각주 자리표시자를 찾을 수 없습니다: ' + $entry.Key)
        }
        $position = $range.Start
        $range.Text = ''
        $anchor = $document.Range($position, $position)
        $null = $document.Footnotes.Add($anchor, [Type]::Missing, $entry.Value)
    }

    $null = $document.Fields.Update()
    foreach ($section in $document.Sections) {
        foreach ($header in $section.Headers) { $null = $header.Range.Fields.Update() }
        foreach ($footer in $section.Footers) { $null = $footer.Range.Fields.Update() }
    }
    $document.SaveAs2($savedPath, 16)
    $document.ExportAsFixedFormat($pdfPath, 17)
}
finally {
    if ($null -ne $document) { try { $document.Close($false) } catch { } }
    try { $word.Quit() } catch { }
}
Copy-Item -LiteralPath $savedPath -Destination $docxPath -Force
Get-Item -LiteralPath $docxPath, $pdfPath | Select-Object FullName, Length, LastWriteTime
