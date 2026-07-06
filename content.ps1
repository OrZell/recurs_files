$RootPath = "C:\Users\Or\Downloads\recursive_mover"
$OutputFile = "C:\Users\Or\Downloads\ProjectDump.txt"

# מאפס את קובץ הפלט
"" | Out-File -FilePath $OutputFile -Encoding UTF8

Get-ChildItem -Path $RootPath -Recurse | ForEach-Object {

    if ($_.PSIsContainer) {
        Add-Content $OutputFile "========================================"
        Add-Content $OutputFile "DIRECTORY: $($_.FullName)"
        Add-Content $OutputFile "========================================"
        Add-Content $OutputFile ""
    }
    else {
        Add-Content $OutputFile "----------------------------------------"
        Add-Content $OutputFile "FILE: $($_.FullName)"
        Add-Content $OutputFile "----------------------------------------"

        try {
            Get-Content $_.FullName -Raw -ErrorAction Stop |
                Add-Content $OutputFile
        }
        catch {
            Add-Content $OutputFile "[Unable to read file]"
        }

        Add-Content $OutputFile ""
        Add-Content $OutputFile ""
    }
}

Write-Host "Done. Output saved to $OutputFile"