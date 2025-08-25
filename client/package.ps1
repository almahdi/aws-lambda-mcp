# package.ps1 - Compress package folder contents and lambda.py
# Copyright (c) 2025 Ali Almahdi - https://www.ali.ac
# Licensed under the MIT License - see LICENSE file for details

# Define the output zip file name
$outputZip = "deployment-package.zip"

# Remove existing zip file if it exists
if (Test-Path $outputZip) {
    Write-Host "Removing existing $outputZip..."
    Remove-Item $outputZip -Force
}

# Create a temporary directory to stage files
$tempDir = "temp-package"
if (Test-Path $tempDir) {
    Remove-Item $tempDir -Recurse -Force
}
New-Item -ItemType Directory -Path $tempDir | Out-Null

# Copy package folder contents to temp directory
if (Test-Path "package") {
    Write-Host "Copying package folder contents..."
    Copy-Item -Path "package\*" -Destination $tempDir -Recurse -Force
} else {
    Write-Host "Warning: package folder not found!"
}

# Copy lambda_function.py to temp directory
if (Test-Path "lambda_function.py") {
    Write-Host "Copying lambda_function.py..."
    Copy-Item -Path "lambda_function.py" -Destination $tempDir -Force
} else {
    Write-Host "Warning: lambda_function.py not found!"
}

# Create the zip file using PowerShell's Compress-Archive
Write-Host "Creating zip file: $outputZip..."
Compress-Archive -Path "$tempDir\*" -DestinationPath $outputZip -CompressionLevel Optimal

# Clean up temporary directory
Write-Host "Cleaning up temporary files..."
Remove-Item $tempDir -Recurse -Force

Write-Host "Packaging complete! Created: $outputZip"

# Show the size of the created zip file
if (Test-Path $outputZip) {
    $zipSize = (Get-Item $outputZip).Length
    $zipSizeMB = [math]::Round($zipSize / 1MB, 2)
    Write-Host "Zip file size: $zipSizeMB MB"
}