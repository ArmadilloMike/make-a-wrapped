#!/usr/bin/env pwsh

# Start the Make a Wrapped Flask app on Windows.
# Usage: ./start.ps1 [host] [port]

$ErrorActionPreference = "Stop"

$bindHost = if ($args.Count -ge 1) { $args[0] } else { "0.0.0.0" }
$bindPort = if ($args.Count -ge 2) { $args[1] } else { "5000" }

$env:FLASK_DEBUG = "0"
Write-Host "Starting Flask server on ${bindHost}:${bindPort}..."
python (Join-Path $PSScriptRoot "wrapped-fm.py") $bindHost $bindPort
