param(
    [Parameter(Mandatory = $true)][string]$DocxPath,
    [Parameter(Mandatory = $true)][string]$PdfPath
)
$ErrorActionPreference = 'Stop'
$word = New-Object -ComObject Word.Application
$word.Visible = $false
$word.DisplayAlerts = 0
$document = $null
try {
    $document = $word.Documents.Open($DocxPath, $false, $true, $false)
    $document.ExportAsFixedFormat($PdfPath, 17)
}
finally {
    if ($null -ne $document) { try { $document.Close($false) } catch { } }
    try { $word.Quit() } catch { }
}
Get-Item -LiteralPath $PdfPath | Select-Object FullName, Length
