# PowerShell script to find duplicate files
$allFiles = Get-ChildItem -Recurse -File
$fileHashes = @{}

foreach ($file in $allFiles) {
    $hash = Get-FileHash -Algorithm MD5 -Path $file.FullName | Select-Object -ExpandProperty Hash
    if ($fileHashes.ContainsKey($hash)) {
        $fileHashes[$hash] += @($file.FullName)
    } else {
        $fileHashes[$hash] = @($file.FullName)
    }
}

# Output duplicate file groups
$duplicateGroups = $fileHashes.Values | Where-Object {$_.Count -gt 1}
Write-Output "Found " + $duplicateGroups.Count + " groups of duplicate files:"

$outputFile = "duplicate_files.txt"
if (Test-Path $outputFile) {
    Remove-Item $outputFile
}

$groupIndex = 1
foreach ($group in $duplicateGroups) {
    $currentHash = $fileHashes.Keys | Where-Object {$fileHashes[$_] -eq $group} | Select-Object -First 1
    $groupInfo = "Group " + $groupIndex + ": Hash " + $currentHash
    Write-Output $groupInfo
    Add-Content -Path $outputFile -Value $groupInfo
    
    foreach ($filePath in $group) {
        $fileInfo = "  - " + $filePath
        Write-Output $fileInfo
        Add-Content -Path $outputFile -Value $fileInfo
    }
    
    Write-Output ""
    Add-Content -Path $outputFile -Value ""
    $groupIndex++
}

Write-Output "Duplicate file list saved to " + $outputFile