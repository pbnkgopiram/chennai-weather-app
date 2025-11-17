# UV PowerShell Wrapper
# This script allows you to use 'uv' commands directly in PowerShell
# Save this as uv.ps1 and run it before using uv commands

# Create a function alias for uv
function uv {
    param(
        [Parameter(ValueFromRemainingArguments=$true)]
        [string[]]$Arguments
    )
    
    & python -m uv @Arguments
}

# Export the function so it's available in the current session
Export-ModuleMember -Function uv
