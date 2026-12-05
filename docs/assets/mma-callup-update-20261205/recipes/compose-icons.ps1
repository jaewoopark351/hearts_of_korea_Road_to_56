$ErrorActionPreference='Stop'
$assetRoot='C:/hoi/test/mma-callup-20261205-01/agent-assets'
Add-Type -AssemblyName System.Drawing
Add-Type -Path @("$assetRoot/recipe/IconRenderer.cs","$assetRoot/recipe/MmaGovernmentMark.cs") -ReferencedAssemblies System.Drawing
$crop=[MmaGovernmentMark]::Extract("$assetRoot/rda-ci-original-10.png","$assetRoot/inputs/government-common-taegeuk.png")
foreach($stage in @(1,2)) {
 $short='nrsc_manpower_administration_'+$stage
 [MmaGovernmentMark]::Compose("$assetRoot/inputs/ideas-fascism.png","$assetRoot/inputs/government-common-taegeuk.png","$assetRoot/NanumGothic-Bold.ttf","$assetRoot/staged/$short.dds","$assetRoot/preview/$short.png","$assetRoot/before/$short.dds",$stage)
}
$result=[ordered]@{method='Native System.Drawing composition; exact colored common-government mark crop, no AI image generation';crop=@($crop.X,$crop.Y,$crop.Width,$crop.Height);outputs=@()}
foreach($stage in @(1,2)) {
 $short='nrsc_manpower_administration_'+$stage
 $result.outputs+=@{path="$assetRoot/staged/$short.dds";sha256=(Get-FileHash "$assetRoot/staged/$short.dds" -Algorithm SHA256).Hash.ToLowerInvariant();preview="$assetRoot/preview/$short.png"}
}
[IO.File]::WriteAllText("$assetRoot/composition-result.json",($result | ConvertTo-Json -Depth 8),(New-Object Text.UTF8Encoding $false))
$result | ConvertTo-Json -Depth 8
