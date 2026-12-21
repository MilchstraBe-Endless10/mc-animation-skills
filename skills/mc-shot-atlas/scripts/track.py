"""Run the compiled sparse tracker after measure.py."""
import subprocess
import sys
from pathlib import Path
import numpy as np

if __name__=='__main__':
    cache=Path(sys.argv[1]).resolve()
    for meta in sorted(cache.glob('BV*/pts.npz')):
        output=meta.with_name('flow.bin')
        with output.open('xb') as f:
            subprocess.run([str(cache/'flow'),str(meta.with_name('track.y'))],stdout=f,check=True)
        if output.stat().st_size!=(len(np.load(meta)['pick'])-1)*400:
            raise ValueError(f'incomplete track {output}')
        print(meta.parent.name)
