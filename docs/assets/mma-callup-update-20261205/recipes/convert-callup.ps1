$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Drawing
Add-Type -Path 'C:/hoi/test/mma-callup-art-20261205-01/recipe/ConvertCallup.cs' -ReferencedAssemblies System.Drawing,System.Core
$mmaConversionResult = [ConvertCallup]::Run(
    'C:/hoi/test/mma-callup-art-20261205-01/input/generated_callup_notice.png',
    'C:/hoi/test/mma-callup-art-20261205-01/before/report_event_korean_war_march.dds',
    'C:/hoi/test/mma-callup-art-20261205-01/staged/report_event_korean_war_march.dds',
    'C:/hoi/test/mma-callup-art-20261205-01/preview/generated-callup-210x176.png',
    'C:/hoi/test/mma-callup-art-20261205-01/preview/replacement-mask-210x176.png'
)
$mmaConversionJson = $mmaConversionResult | ConvertTo-Json -Depth 5
[System.IO.File]::WriteAllText('C:/hoi/test/mma-callup-art-20261205-01/conversion-metadata.json',$mmaConversionJson,[System.Text.UTF8Encoding]::new($false))
$mmaConversionJson
