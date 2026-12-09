$ErrorActionPreference = 'Continue'
$folder = 'C:\Users\bhsn5\Projects\앱인토스\tmp\docx\agac-template'
$names = @('variant-document', 'variant-footnotes', 'variant-both')
foreach ($name in $names) {
    $word = New-Object -ComObject Word.Application
    $word.Visible = $false
    $word.DisplayAlerts = 0
    $document = $null
    try {
        $docx = Join-Path $folder ($name + '.docx')
        $pdf = Join-Path $folder ($name + '.pdf')
        $document = $word.Documents.Open($docx, $false, $true, $false)
        $document.ExportAsFixedFormat($pdf, 17)
        Write-Output ($name + ': OPENED')
    }
    catch {
        Write-Output ($name + ': FAILED: ' + $_.Exception.Message)
    }
    finally {
        if ($null -ne $document) { try { $document.Close($false) } catch { } }
        try { $word.Quit() } catch { }
    }
}
