"""Read process memory statistics and mappings from Linux /proc."""

from pathlib import Path

pid = 'self'
status = Path(f'/proc/{pid}/status').read_text(errors='replace').splitlines()
for line in status:
    if line.startswith(('VmSize:', 'VmRSS:', 'VmData:', 'VmStk:')):
        print(line)

print('--- first mappings ---')
for line in Path(f'/proc/{pid}/maps').read_text(errors='replace').splitlines()[:6]:
    print(line)
