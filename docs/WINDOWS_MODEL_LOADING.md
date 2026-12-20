# Windows model loading: OSError 1455

If `AutoModelForCausalLM.from_pretrained` fails inside `safe_open` with "The paging file is too small for this operation to complete", Windows could not support the memory allocation. This is not a verdict-scoring failure or proof of GPU VRAM exhaustion. The 4-bit model can still need system memory during checkpoint loading.

1. Save notebook work; shut down unused Jupyter/Python kernels and restart Windows.
2. Check available disk space and Task Manager > Performance > Memory > Committed (used / limit).
3. Win+R > SystemPropertiesAdvanced > Performance Settings > Advanced > Virtual memory Change. Prefer automatically managed paging files with adequate disk space. Apply and reboot if needed.
4. If system-managed paging is already enabled and the error persists, diagnose actual RAM, commit limit, page file allocation and disk space before setting a custom size.
5. Retry the operation that failed using the original environment. Changing the model revision, quantization or decoding would make the new run difficult to compare. The [six reading chapters](../notebooks/) can be opened without loading the model.

Read-only PowerShell diagnostics:

```powershell
Get-CimInstance Win32_ComputerSystem | Select-Object AutomaticManagedPagefile,@{N='RAM_GB';E={[math]::Round($_.TotalPhysicalMemory/1GB,1)}}
Get-CimInstance Win32_PageFileUsage | Select-Object Name,AllocatedBaseSize,CurrentUsage,PeakUsage
Get-PSDrive -PSProvider FileSystem | Select-Object Name,@{N='Free_GB';E={[math]::Round($_.Free/1GB,1)}}
```

Page-file usage values are in MB. Keep local diagnostics private. Microsoft guidance: https://learn.microsoft.com/en-us/troubleshoot/windows-client/performance/how-to-determine-the-appropriate-page-file-size-for-64-bit-versions-of-windows and https://learn.microsoft.com/en-us/troubleshoot/windows-client/performance/slow-page-file-growth-memory-allocation-errors

Notebook07 preflight can save a manifest before loading the model. A manifest is not proof of completed inference. A successful run prints completed calls and exports the Development07 ZIP. Previous archives remain unchanged.

## VS Code cannot find the notebook kernel

In the repository PowerShell terminal, check that `.venv\Scripts\python.exe` exists. If missing, create it with `py -3.12 -m venv .venv`. Install `ipykernel` and `jupyter` using that exact Python executable, then register it: ` .\.venv\Scripts\python.exe -m ipykernel install --user --name foresightai --display-name "Python 3.12 (ForesightAI)"`. Confirm registration using ` .\.venv\Scripts\python.exe -m jupyter kernelspec list`. Ensure the Python and Jupyter VS Code extensions are installed and enabled. In the command palette select Python: Select Interpreter, enter the full `.venv\Scripts\python.exe` path, reload the window, then use Select Kernel > Python Environments. The displayed custom name may vary. Reading saved notebook results does not require GPU inference.
