param([Parameter(Mandatory)][ValidatePattern('^[A-Za-z0-9_.-]{1,64}$')][string]$Account)
Import-Module ActiveDirectory -ErrorAction Stop
Get-ADUser -Identity $Account -Properties LockedOut,Enabled,PasswordLastSet |
  Select-Object SamAccountName,Enabled,LockedOut,PasswordLastSet
Get-ADPrincipalGroupMembership -Identity $Account | Select-Object Name
