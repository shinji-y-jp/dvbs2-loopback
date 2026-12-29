#!/usr/bin/env python3
"""Ubuntu H.266 live loopback. Press q in FFplay or Ctrl+C in the terminal."""
import argparse
import os
from pathlib import Path
import shutil
import subprocess as sp
import sys
import time

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--test", action="store_true", help="use a moving test pattern")
    p.add_argument("--device", default="/dev/video0")
    p.add_argument("--size", help="camera input size, e.g. 1280x720")
    p.add_argument("--format", help="camera format, e.g. mjpeg or yuyv422")
    p.add_argument("--encoder", help="path to vvencapp")
    a = p.parse_args()
    enc = a.encoder or shutil.which("vvencapp")
    if not enc:
        candidates = sorted((Path.home()/"src/vvenc/bin").glob("release*/vvencapp"))
        enc = next((str(x) for x in candidates if os.access(x, os.X_OK)), None)
    if not enc:
        p.error("vvencapp が見つかりません。--encoder で実行ファイルを指定してください。")
    src = ["ffmpeg","-hide_banner","-loglevel","warning","-nostdin"]
    if a.test:
        src += ["-re","-f","lavfi","-i","testsrc2=size=640x480:rate=5"]
    else:
        src += ["-f","v4l2"]
        if a.format:
            src += ["-input_format", a.format]
        if a.size:
            src += ["-video_size", a.size]
        src += ["-i", a.device]
    src += ["-an","-vf","fps=5,scale=640:480:force_original_aspect_ratio=decrease:force_divisible_by=2,pad=640:480:(ow-iw)/2:(oh-ih)/2,setsar=1,format=yuv420p",
            "-f","rawvideo","pipe:1"]
    play = ["ffplay","-hide_banner","-autoexit","-window_title","H.266 loopback | 640x480 | 5 fps",
            "-f","vvc","-framerate","5","-probesize","2048","-analyzeduration","200000",
            "-threads","2","-sync","video","-noframedrop","-vf","setpts=N/(5*TB)","-i","pipe:0"]
    jobs = []
    print("H.266 640x480 5 fps | faster QP 35 |",enc,"| 終了 Ctrl+C / q",flush=True)
    try:
        # Keep the bitstream separate from both stdout and stderr diagnostics.
        r,w = os.pipe()
        with os.fdopen(r,"rb") as reader, os.fdopen(w,"wb") as writer:
            player = sp.Popen(play,stdin=reader)
            jobs.append(("ffplay",player))
            camera = sp.Popen(src,stdout=sp.PIPE)
            jobs.append(("ffmpeg",camera))
            with camera.stdout:
                encoder = sp.Popen([enc,"-i","-","-s","640x480","-c","yuv420","-r","5",
                                    "--preset","faster","-q","35","-o",f"/dev/fd/{w}"],
                                   stdin=camera.stdout,pass_fds=(w,))
                jobs.append(("vvencapp",encoder))
        while player.poll() is None:
            for name,proc in jobs[1:]:
                if proc.poll() is not None:
                    print(f"\n{name} stopped ({proc.returncode})",file=sys.stderr)
                    return 1
            time.sleep(.15)
        return player.returncode
    except KeyboardInterrupt:
        return 0
    except OSError as exc:
        print(exc,file=sys.stderr)
        return 1
    finally:
        for _,proc in reversed(jobs):
            if proc.poll() is None:
                proc.terminate()
        for _,proc in jobs:
            try:
                proc.wait(timeout=2)
            except sp.TimeoutExpired:
                proc.kill()
                proc.wait()

if __name__ == "__main__":
    sys.exit(main())
