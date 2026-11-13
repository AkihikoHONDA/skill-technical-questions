#requires -Version 5.1
<#
.SYNOPSIS
Copies the technical-questions skill into a personal or project skills directory.
.DESCRIPTION
Local copy only. Does not overwrite an existing skill or modify settings.
Use -WhatIf to preview the destination. No network or installation commands run.
#>
[CmdletBinding(SupportsShouldProcess = $true)]
param(
    [ValidateSet('Personal', 'Project')]
    [string]$Scope = 'Personal',
    [string]$ProjectRoot = (Get-Location).Path,
    [string]$ConfigRoot = ''
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

function Get-ExpandedFullPath {
    param([Parameter(Mandatory = $true)][string]$Value)
    $expanded = [Environment]::ExpandEnvironmentVariables($Value)
    $userHome = [Environment]::GetFolderPath('UserProfile')
    if ($expanded -eq '~') {
        $expanded = $userHome
    } elseif ($expanded.StartsWith('~/') -or $expanded.StartsWith('~\')) {
        $expanded = Join-Path $userHome $expanded.Substring(2)
    }
    if (-not [IO.Path]::IsPathRooted($expanded)) {
        $expanded = Join-Path (Get-Location).Path $expanded
    }
    return [IO.Path]::GetFullPath($expanded)
}

$skillName = 'technical-questions'
$source = Join-Path $PSScriptRoot $skillName
if (-not (Test-Path -LiteralPath (Join-Path $source 'SKILL.md') -PathType Leaf)) {
    throw 'Source SKILL.md is missing. Keep Install.ps1 beside the technical-questions folder.'
}

if ($Scope -eq 'Project') {
    if (-not [string]::IsNullOrWhiteSpace($ConfigRoot)) {
        throw '-ConfigRoot applies only to -Scope Personal.'
    }
    $project = Get-ExpandedFullPath $ProjectRoot
    if (-not (Test-Path -LiteralPath $project -PathType Container)) {
        throw "Project directory does not exist: $project"
    }
    $skillsRoot = Join-Path (Join-Path $project '.claude') 'skills'
} else {
    if ([string]::IsNullOrWhiteSpace($ConfigRoot)) {
        if (-not [string]::IsNullOrWhiteSpace($env:CLAUDE_CONFIG_DIR)) {
            $ConfigRoot = $env:CLAUDE_CONFIG_DIR
        } else {
            $ConfigRoot = Join-Path ([Environment]::GetFolderPath('UserProfile')) '.claude'
        }
    }
    $skillsRoot = Join-Path (Get-ExpandedFullPath $ConfigRoot) 'skills'
}

$destination = Join-Path $skillsRoot $skillName
if (Test-Path -LiteralPath $destination) {
    throw "Destination already exists: $destination. Review and back it up before replacing it manually."
}

Write-Output "Source:      $source"
Write-Output "Destination: $destination"
if ($PSCmdlet.ShouldProcess($destination, 'Copy the technical-questions skill')) {
    New-Item -ItemType Directory -Path $skillsRoot -Force | Out-Null
    Copy-Item -LiteralPath $source -Destination $destination -Recurse
    if (-not (Test-Path -LiteralPath (Join-Path $destination 'SKILL.md') -PathType Leaf)) {
        throw 'Copy verification failed. Inspect the destination before retrying.'
    }
    Write-Output 'Installed. In Claude Code, invoke /technical-questions with a document path.'
}
