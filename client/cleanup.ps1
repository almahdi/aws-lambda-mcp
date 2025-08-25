# cleanup.ps1 - Remove package folder and deployment zip file
# Copyright (c) 2025 Ali Almahdi - https://www.ali.ac
# Licensed under the MIT License - see LICENSE file for details

Write-Host "Starting cleanup process..."

# Remove the package folder
if (Test-Path "package") {
    Write-Host "Removing package folder..."
    Remove-Item "package" -Recurse -Force
    Write-Host "Package folder removed successfully."
} else {
    Write-Host "Package folder not found - nothing to remove."
}

# Remove the deployment zip file
$zipFile = "deployment-package.zip"
if (Test-Path $zipFile) {
    Write-Host "Removing $zipFile..."
    Remove-Item $zipFile -Force
    Write-Host "Deployment zip file removed successfully."
} else {
    Write-Host "Deployment zip file not found - nothing to remove."
}

Write-Host "Cleanup complete!"
