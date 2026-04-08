# Build Script for The Genesis Grid Core Kernel

$compilerOptions = "gcc", "clang", "cl"

Write-Host "Attempting to build dispatcher.c..."

# We don't know the user's setup, so check for common compilers
if (Get-Command gcc -ErrorAction SilentlyContinue) {
    gcc dispatcher.c -o dispatcher.exe
    Write-Host "Success! Built dispatcher.exe using gcc." -ForegroundColor Green
} elseif (Get-Command clang -ErrorAction SilentlyContinue) {
    clang dispatcher.c -o dispatcher.exe
    Write-Host "Success! Built dispatcher.exe using clang." -ForegroundColor Green
} elseif (Get-Command cl -ErrorAction SilentlyContinue) {
    cl.exe dispatcher.c
    Write-Host "Success! Built dispatcher.exe using cl (MSVC)." -ForegroundColor Green
} else {
    Write-Host "ERROR: No C compiler found (gcc, clang, cl). Please install one to compile the core kernel." -ForegroundColor Red
}
