#!/usr/bin/env python3
"""H.266 1280x720 5 fps DVB-S2 local loopback. No radio. q or Ctrl+C stops playback.
Modem and verification adapted from https://github.com/shinji-y-jp/dvbs2-loopback
GPL-3.0-or-later https://www.gnu.org/licenses/gpl-3.0.html"""
# SPDX-License-Identifier: GPL-3.0-or-later
import argparse
import os
from pathlib import Path
import shutil
import signal
import subprocess as sp
import sys
import tempfile
import time


PACKET = 188


def local_modems(root):
    home = Path.home()
    folders = [Path.cwd(), Path(__file__).resolve().parent, home/"dvbs2-loopback",
               home/"src/dvbs2-loopback", *home.glob("dvbs2-loopback*")]
    if root:
        folders = [root.expanduser().resolve()]
    elif all(shutil.which(n) for n in ("dvbs2-tx","dvbs2-rx")):
        return
    for folder in folders:
        prefix = folder/".local"
        if all((prefix/"bin"/n).is_file() for n in ("dvbs2-tx","dvbs2-rx")):
            for key, paths in (("PATH",["bin"]), ("LD_LIBRARY_PATH",["lib","lib64"]),
                               ("PYTHONPATH",["python"])):
                os.environ[key] = os.pathsep.join([str(prefix/d) for d in paths] +
                                                   ([os.environ[key]] if os.getenv(key) else []))
            print("Modem:", prefix, flush=True)
            return
    if root:
        raise RuntimeError("指定フォルダー内の .local/bin にモデムがありません")


def source(a):
    src = ["ffmpeg","-hide_banner","-loglevel","warning" if a.test or a.self_test else "info","-nostdin"]
    if a.test or a.self_test:
        src += ([] if a.self_test else ["-re"]) + ["-f","lavfi","-i","testsrc2=size=1280x720:rate=5"]
    else:
        src += ["-nostats","-f","v4l2"]
        if a.format:
            src += ["-input_format", a.format]
        if a.size:
            src += ["-video_size", a.size]
        src += ["-framerate",str(a.camera_fps),"-i", a.device]
    src += ["-an","-vf","fps=5,scale=1280:720:force_original_aspect_ratio=decrease:force_divisible_by=2,pad=1280:720:(ow-iw)/2:(oh-ih)/2,setsar=1,format=yuv420p",
            "-f","rawvideo","pipe:1"]

    if a.self_test:
        src[-3:-3] = ["-frames:v","200"]
    return src


def mux(rate):
    # Fixed 5 fps. Synthetic packet clock in coding order for this local test.
    # FFplay rebuilds presentation times AFTER decoding and picture reordering.
    # Not a general B-frame PTS solution for external receivers.
    return ["ffmpeg","-nostdin","-hide_banner","-loglevel","warning",
            "-f","vvc","-framerate","5","-probesize","32768","-analyzeduration","1000000",
            "-i","pipe:0","-map","0:v:0","-c:v","copy",
            "-bsf:v","setts=ts=N*18000:duration=18000:time_base=1/90000",
            "-muxrate",str(rate),"-muxdelay","0.7","-flush_packets","1",
            "-f","mpegts","pipe:1"]


def modem(rate, tx, fd):
    options = ["--source", "fd", "--sink", "fd", "--in-fd", "0",
               "--out-fd", str(fd), "--sym-rate", str(rate * 1000),
               "--modcod", "QPSK3/4", "--frame-size", "normal",
               "--rolloff", "0.2", "--sps", "2"]
    if tx:
        return ["dvbs2-tx", *options, "--out-iq-format", "fc32", "--pilots"]
    return ["dvbs2-rx", *options, "--in-iq-format", "fc32", "--pilots", "on",
            "--out-stream", "ts"]


def verify(original, received, label):
    data, result = original.read_bytes(), received.read_bytes()
    start = data.find(result)
    if not data or len(result) < len(data) * 0.65 or start < 0 or start % PACKET:
        raise RuntimeError(f"TS mismatch or too short / TS不一致または不足 ({len(result)}/{len(data)})")
    if len(result) % PACKET or any(b != 0x47 for b in result[::PACKET]):
        raise RuntimeError("TS sync error / 同期エラー")
    codec = sp.check_output(["ffprobe","-v","fatal","-f","mpegts","-select_streams","v:0",
                             "-show_entries","stream=codec_name,width,height","-of","csv=p=0",
                             str(received)],timeout=30)
    if b"vvc,1280,720" not in codec:
        raise RuntimeError("VVC 1280x720 not detected")
    # Ignore the incomplete GOP before the first independently decodable picture.
    frames = sp.check_output(["ffmpeg", "-nostdin", "-v", "fatal", "-f", "mpegts",
                              "-i", str(received), "-map", "0:v:0", "-vf","setpts=N/(5*TB)", "-fps_mode",
                              "passthrough", "-f", "framemd5", "-"], timeout=90)
    hashes = [s.split(b",")[-1] for s in frames.splitlines() if not s.startswith(b"#")]
    if len(hashes) < 100 or len(set(hashes)) < 50:
        raise RuntimeError("Too few moving frames / 動画の復元不足")
    if original == received and len(hashes) != 200:
        raise RuntimeError(f"TS ONLY: {len(hashes)}/200 frames")
    detail = "" if original == received else f" matched at packet {start//PACKET}"
    print(f"PASS {label}  {len(result)//PACKET} TS packets{detail}"
          f" | {len(hashes)} decoded frames", flush=True)


def run(a):
    if not a.ts_only:
        local_modems(a.modem_dir)
    enc = a.encoder or shutil.which("vvencapp")
    if not enc:
        enc = next((str(x) for x in sorted((Path.home()/"src/vvenc/bin").glob("release*/vvencapp"))
                    if os.access(x, os.X_OK)), "vvencapp")
    required = [enc,"ffmpeg","ffprobe" if a.self_test else "ffplay"]
    if not a.ts_only:
        required += ["dvbs2-tx","dvbs2-rx"]
    missing = [x for x in required if not shutil.which(x)]
    if missing:
        raise RuntimeError("未検出 " + ", ".join(missing) +
                           "  モデムがローカルの場合は --modem-dir で run.sh のあるフォルダーを指定")
    rate = round(a.sr * 1000 * 48328 / 33282)
    label = "TS ONLY" if a.ts_only else f"DVB-S2 {a.sr} kS/s QPSK 3/4 Pilot ON"
    print(f"{label} | RF OFF | H.266 1280x720 5 fps QP {a.qp} | TS {rate} bit/s", flush=True)
    jobs = []

    def start(cmd, **kwargs):
        proc = sp.Popen(cmd, **kwargs)
        jobs.append(proc)
        return proc

    def via_fd(stream, command):
        r,w = os.pipe()
        reader = os.fdopen(r,"rb")
        try:
            with stream, os.fdopen(w,"wb"):
                start(command(w), stdin=stream, stdout=sys.stderr, pass_fds=(w,))
        except BaseException:
            reader.close()
            raise
        return reader

    def finish():
        deadline = time.monotonic()+240
        for job in jobs:
            code = job.wait(timeout=max(1,deadline-time.monotonic()))
            if code:
                raise RuntimeError(f"{job.args[0]} exit {code}")
        jobs.clear()

    with tempfile.TemporaryDirectory(prefix="vvc-s2-") as tmp:
        original, received = (Path(tmp)/n for n in ("source.ts","rx.ts"))
        try:
            raw = start(source(a),stdout=sp.PIPE).stdout
            vvc = via_fd(raw,lambda fd: [enc,"-i","-","-s","1280x720","-c","yuv420",
                                        "-r","5","--preset","faster","-q",str(a.qp),
                                        "-o",f"/dev/fd/{fd}"])
            if a.self_test:
                with vvc, original.open("wb") as dest:
                    start(mux(rate),stdin=vvc,stdout=dest)
                finish()
                seconds = original.stat().st_size*8/rate
                if abs(seconds-40)>1:
                    raise RuntimeError(f"TS量が40秒分の想定外 ({seconds:.2f}s)")
                if a.ts_only:
                    verify(original,original,label)
                    return
                stream = original.open("rb")
            else:
                with vvc:
                    stream = start(mux(rate),stdin=vvc,stdout=sp.PIPE).stdout
            if not a.ts_only:
                print("TS → IQ → TS  同期待ち",flush=True)
                for tx in (True,False):
                    stream = via_fd(stream, lambda fd: modem(a.sr,tx,fd))
            if a.self_test:
                with stream, received.open("wb") as dest:
                    start(["cat"],stdin=stream,stdout=dest)
                finish()
                verify(original,received,label)
                return
            with stream:
                player = start(["ffplay","-hide_banner","-loglevel","warning","-autoexit",
                                "-window_title",label+" | H.266 1280x720 5 fps | RF OFF","-f","mpegts",
                                "-probesize","200000","-analyzeduration","2000000",
                                "-threads","2","-sync","video","-noframedrop",
                                "-vf","setpts=N/(5*TB)","-i","pipe:0"],stdin=stream)
            while player.poll() is None:
                for proc in jobs[:-1]:
                    if proc.poll() is not None:
                        raise RuntimeError(f"{proc.args[0]} stopped ({proc.returncode})")
                time.sleep(.2)
            if player.returncode:
                raise RuntimeError("ffplay failed")
        finally:
            for job in reversed(jobs):
                if job.poll() is None:
                    job.terminate()
            for job in jobs:
                try:
                    job.wait(timeout=2)
                except sp.TimeoutExpired:
                    job.kill()
                    job.wait()


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--sr",type=int,metavar="KSPS",default=333,help="33 to 333 kS/s (integer). Default 333. QP stays fixed.")
    modes = p.add_mutually_exclusive_group()
    modes.add_argument("--test",action="store_true",help="moving pattern instead of camera")
    modes.add_argument("--self-test",action="store_true",help="headless 200-frame test")
    p.add_argument("--ts-only",action="store_true",help="explicitly bypass both modems")
    p.add_argument("--encoder",help="vvencapp path")
    p.add_argument("--modem-dir",type=Path,help="dvbs2-loopback folder containing .local")
    p.add_argument("--device",default="/dev/video0")
    p.add_argument("--size",default="1280x720",help="camera input size e.g. 1280x720")
    p.add_argument("--format",default="yuyv422",help="camera format e.g. yuyv422")
    p.add_argument("--camera-fps",type=int,default=10,help="camera capture rate, output remains 5 fps")
    p.add_argument("--qp",type=int,default=35)
    a = p.parse_args()
    if not 33 <= a.sr <= 333:
        p.error("--sr must be 33 to 333 kS/s")
    signal.signal(signal.SIGTERM,lambda *_: sys.exit(143))
    try:
        run(a)
    except KeyboardInterrupt:
        return 130
    except (OSError,RuntimeError,sp.SubprocessError) as err:
        print("ERROR",err,file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
