$ErrorActionPreference='Stop'
Set-Location $PSScriptRoot
Add-Type -AssemblyName System.Speech
$voz=New-Object System.Speech.Synthesis.SpeechSynthesizer
$voz.SelectVoice('Microsoft Maria Desktop')
$voz.Rate=-1
New-Item -ItemType Directory -Force -Path audio | Out-Null
$i=0
foreach($linha in Get-Content roteiro.md -Encoding UTF8){
 if($linha.Trim() -and !$linha.StartsWith('#')){
 $voz.SetOutputToWaveFile("$PWD\audio\$i.wav")
 $voz.Speak($linha)
 $voz.SetOutputToNull()
 $i++
 }
}
$voz.Dispose()
Write-Output "$i WAV"
