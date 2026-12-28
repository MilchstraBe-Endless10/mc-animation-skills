"""Local video -> PTS and subsampled luma for motion analysis. No network."""
import argparse
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import time
import av
import numpy as np


def measure(job):
    path, out = job
    now = time.monotonic()
    dest = out/path.stem
    dest.mkdir()
    pts, pick = [], []
    with av.open(str(path)) as movie, (dest/'small.y').open('xb') as small, (dest/'track.y').open('xb') as tracks:
        stream = movie.streams.video[0]
        stream.thread_count = 2
        duration = movie.duration / av.time_base
        for i, frame in enumerate(movie.decode(stream)):
            if frame.width != 1280 or frame.height != 720 or frame.format.name not in ('yuv420p', 'yuvj420p'):
                frame = frame.reformat(width=1280, height=720, format='yuv420p')
            pos = float(frame.time)
            pts.append(pos)
            plane = frame.planes[0]
            y = np.frombuffer(plane, np.uint8).reshape(-1, plane.line_size)[:720, :1280]
            # A small spatial average avoids reading only a single pixel per tile.
            low = y[5::20, 5::20].astype(np.uint16)
            low += y[15::20, 15::20]
            low += y[5::20, 15::20]
            low += y[15::20, 5::20]
            small.write((low >> 2).astype(np.uint8).tobytes())
            if not pick or pos - pts[pick[-1]] >= .121:
                pick.append(i)
                tracks.write(y[5::10, 5::10].tobytes())
    if not pts or not np.all(np.diff(pts) > 0) or duration <= pts[-1]:
        raise ValueError((path.name, pts[-3:], duration))
    np.savez(dest/'pts.npz', seconds=pts, pick=pick, duration=duration)
    print(path.stem, len(pts), round(duration, 4), 'took', round(time.monotonic()-now, 1), flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('media', type=Path)
    parser.add_argument('cache', type=Path)
    parser.add_argument('--jobs', type=int, default=3)
    args = parser.parse_args()
    if args.jobs < 1:
        parser.error('--jobs must be >= 1')
    args.cache.mkdir(parents=True, exist_ok=True)
    files = [p for p in args.media.glob('BV*_p*.mp4') if not (args.cache/p.stem/'pts.npz').is_file()]
    files.sort(key=lambda x: x.stat().st_size)
    with ProcessPoolExecutor(max_workers=args.jobs) as pool:
        list(pool.map(measure, [(p, args.cache) for p in files]))
