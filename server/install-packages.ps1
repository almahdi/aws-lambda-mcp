# install-packages.ps1
# Copyright (c) 2025 Ali Almahdi - https://www.ali.ac
# Licensed under the MIT License - see LICENSE file for details

# Check if 'package' directory exists, create if not
if (-not (Test-Path -Path "package" -PathType Container)) {
	Write-Host "'package' directory does not exist. Creating..."
	New-Item -ItemType Directory -Path "package" | Out-Null
}

$pipCommand1 = 'pip install --platform manylinux2014_x86_64 --target=package --implementation cp --python-version 3.13 --only-binary=:all: --upgrade aws-lambda-powertools'
Write-Host "Running: $pipCommand1"
Invoke-Expression $pipCommand1

$pipCommand2 = 'pip install --platform manylinux2014_x86_64 --target=package --implementation cp --python-version 3.13 --only-binary=:all: --upgrade awslabs.mcp-lambda-handler'
Write-Host "Running: $pipCommand2"
Invoke-Expression $pipCommand2