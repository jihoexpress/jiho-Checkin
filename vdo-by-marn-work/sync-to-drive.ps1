# ดึงคลิปที่เสร็จแล้วจาก GitHub แล้วคัดลอกลง Google Drive แยกโฟลเดอร์ตามงาน
# กฎอยู่ใน vdo-by-marn-work\บันทึกงานลง-Google-Drive.md
param(
  [string]$Drive  = 'J:\ไดรฟ์ของฉัน\งานคลิป Ai',
  [string]$Local  = (Join-Path $env:USERPROFILE 'jiho-Checkin'),
  [string]$Branch = 'claude/gifted-ptolemy-tiywqr',
  [string]$Repo   = 'https://github.com/jihoexpress/jiho-checkin.git'
)
$ErrorActionPreference = 'Stop'
[Console]::OutputEncoding = [Text.Encoding]::UTF8

if (-not (Get-Command git -ErrorAction SilentlyContinue)) { throw 'ไม่พบ Git: ติดตั้ง Git for Windows ก่อน (https://git-scm.com)' }
if ($Drive -match '^[A-Za-z]:' -and -not (Test-Path ($Drive.Substring(0,2) + '\'))) { throw "ไม่พบไดรฟ์ $($Drive.Substring(0,2)) : เปิด Google Drive for desktop ก่อน" }

# 1) ดึงงานล่าสุด (เฉพาะโฟลเดอร์ projects)
if (-not (Test-Path (Join-Path $Local '.git'))) {
  Write-Host "โคลนงานครั้งแรกไปที่ $Local ..."
  git -c core.quotepath=false clone --filter=blob:none --no-checkout --branch $Branch $Repo $Local
  git -C $Local sparse-checkout set vdo-by-marn-work/projects
  git -C $Local checkout $Branch
} else {
  Write-Host 'ดึงงานล่าสุด ...'
  git -C $Local fetch origin $Branch
  git -C $Local checkout $Branch
  git -C $Local reset --hard "origin/$Branch"
}

# 2) คัดลอกเฉพาะผลงาน แยกโฟลเดอร์ตามงาน
$src = Join-Path (Join-Path $Local 'vdo-by-marn-work') 'projects'
$skip = '[\\/](anim|characters|__pycache__)[\\/]'
$files = Get-ChildItem -Path $src -Recurse -File | Where-Object {
  $rel = $_.FullName.Substring($src.Length)
  ($rel -notmatch $skip) -and (
    $_.Extension -in '.mp4','.srt' -or
    $_.Name -like '*-บทพากย์.md' -or $_.Name -like '*โพสต์*.md' -or $_.Name -like '*แคปชั่น*.md' -or
    ($rel -match '[\\/]bible[\\/]assets[\\/]' -and $_.Extension -in '.png','.jpg')
  )
}
$n = 0
foreach ($f in $files) {
  $rel  = $f.FullName.Substring($src.Length).TrimStart('\','/')
  $dest = Join-Path $Drive $rel
  if ((Test-Path $dest) -and ((Get-Item $dest).LastWriteTime -ge $f.LastWriteTime) -and ((Get-Item $dest).Length -eq $f.Length)) { continue }
  New-Item -ItemType Directory -Force -Path (Split-Path $dest) | Out-Null
  Copy-Item -LiteralPath $f.FullName -Destination $dest -Force
  Write-Host "บันทึก: $rel"; $n++
}
Write-Host ""
Write-Host "เสร็จแล้ว: คัดลอกใหม่ $n ไฟล์ ไปที่ $Drive"
