#!/usr/bin/env python3
"""Video decode benchmark using AMD AMF."""
import subprocess
import time
import sys

def benchmark_ffmpeg_decode(input_file, iterations=5):
    cmd = [
        'ffmpeg', '-hwaccel', 'vaapi', '-hwaccel_device', '/dev/dri/renderD128',
        '-i', input_file, '-f', 'null', '-'
    ]
    
    times = []
    for i in range(iterations):
        start = time.perf_counter()
        subprocess.run(cmd, capture_output=True)
        elapsed = time.perf_counter() - start
        times.append(elapsed)
    
    avg = sum(times) / len(times)
    print(f"Average decode time: {avg:.2f}s")
    return avg

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("Usage: python decode_benchmark.py <video_file>")
        sys.exit(1)
    benchmark_ffmpeg_decode(sys.argv[1])
