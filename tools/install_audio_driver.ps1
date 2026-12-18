# Installs the Intel Smart Sound Technology driver from Windows Update for the audio controller
# PCI\VEN_8086&DEV_A0C8 (CC_0401), then rescans devices. Must run elevated.
$log = 'D:\Edit video MHY\tools\install_audio_driver.log'
Start-Transcript -Path $log -Force | Out-Null
try {
    $session = New-Object -ComObject Microsoft.Update.Session
    $searcher = $session.CreateUpdateSearcher()
    $searcher.ServerSelection = 2
    $searcher.Online = $true
    $result = $searcher.Search("IsInstalled=0 and Type='Driver'")
    $updates = New-Object -ComObject Microsoft.Update.UpdateColl
    foreach ($u in $result.Updates) {
        if ($u.DriverHardwareID -match 'dev_a0c8|ven_10ec&dev_0256') {
            if (-not $u.EulaAccepted) { $u.AcceptEula() }
            [void]$updates.Add($u)
            "Selected: $($u.Title)"
        }
    }
    if ($updates.Count -eq 0) { throw 'Audio driver update not found.' }

    $dl = $session.CreateUpdateDownloader()
    $dl.Updates = $updates
    "Download result: $($dl.Download().ResultCode)"

    $inst = $session.CreateUpdateInstaller()
    $inst.Updates = $updates
    $ir = $inst.Install()
    "Install result: $($ir.ResultCode)  RebootRequired: $($ir.RebootRequired)"

    pnputil /scan-devices
    'DONE'
} catch {
    "ERROR: $_"
} finally {
    Stop-Transcript | Out-Null
}
