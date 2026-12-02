$ErrorActionPreference = 'Stop'
$docSource = [System.IO.Path]::GetFullPath((Join-Path $PSScriptRoot 'entrega/Manual_tecnico_UPEC.docx'))
$pdfTarget = [System.IO.Path]::GetFullPath((Join-Path $PSScriptRoot 'entrega/Manual_tecnico_UPEC.pdf'))
$docRenderApp = $null
$docRenderFile = $null
try {
    $docRenderApp = New-Object -ComObject Word.Application
    $docRenderApp.Visible = $false
    $docRenderApp.DisplayAlerts = 0
    $docRenderApp.AutomationSecurity = 3
    $docRenderFile = $docRenderApp.Documents.Open($docSource, $false, $false)
    $docRenderFile.Fields.Update() | Out-Null
    $docRenderFile.Repaginate()
    foreach ($docToc in $docRenderFile.TablesOfContents) { $docToc.Update() }
    $docRenderFile.Repaginate()
    $docRenderFile.Save()
    $docRenderFile.ExportAsFixedFormat($pdfTarget, 17)
    Write-Output ('WORD_EXPORT_OK ' + $pdfTarget)
    Write-Output ('PAGES ' + $docRenderFile.ComputeStatistics(2))
} finally {
    if ($null -ne $docRenderFile) { $docRenderFile.Close(0) }
    if ($null -ne $docRenderApp) { $docRenderApp.Quit() }
}
