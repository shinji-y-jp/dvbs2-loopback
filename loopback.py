#!/usr/bin/env python3
"""Local DVB-S2 laboratory. All GNU Radio endpoints are file descriptors."""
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

RATES = {333: ("640:360", "300k", "330k", "165k"),
         125: ("320:180", "100k", "115k", "60k")}
PACKET = 188


def encoder(rate, camera=None, offline=False):
    size, avg, peak, buffer = RATES[rate]
    # 48408 BCH input bits minus 80 BBHEADER bits. 360 slots + header + 22 pilots.
    mux = round(rate * 1000 * (48408 - 80) / (32400 + 90 + 22 * 36))
    cmd = ["ffmpeg", "-nostdin", "-hide_banner", "-loglevel", "error"]
    if camera:
        cmd += ["-f", "v4l2", "-input_format", "yuyv422", "-video_size",
                "1280x720", "-framerate", "10", "-i", camera]
    else:
        if not offline:
            cmd += ["-re"]
        cmd += ["-f", "lavfi", "-i", "testsrc2=size=640x360:rate=10"]
    if offline:
        cmd += ["-t", "25"]
    return cmd + [
        "-an", "-vf", "scale=" + size, "-pix_fmt", "yuv420p",
        "-c:v", "libx265", "-preset", "ultrafast", "-tune", "zerolatency",
        "-x265-params", "pools=none:log-level=error:repeat-headers=1:keyint=10:scenecut=0",
        "-b:v", avg, "-maxrate", peak, "-bufsize", buffer, "-muxrate", str(mux),
        "-muxdelay", "0.7", "-flush_packets", "1", "-f", "mpegts", "pipe:1"]


def modem(rate, tx, fd):
    options = ["--source", "fd", "--sink", "fd", "--in-fd", "0",
               "--out-fd", str(fd), "--sym-rate", str(rate * 1000),
               "--modcod", "QPSK3/4", "--frame-size", "normal",
               "--rolloff", "0.2", "--sps", "2"]
    if tx:
        return ["dvbs2-tx", *options, "--out-iq-format", "fc32", "--pilots"]
    return ["dvbs2-rx", *options, "--in-iq-format", "fc32", "--pilots", "on",
            "--out-stream", "ts"]


def check(offline):
    names = ["ffmpeg", "dvbs2-tx", "dvbs2-rx"]
    if not offline:
        names.append("ffplay")
    missing = [name for name in names if not shutil.which(name)]
    if missing:
        raise RuntimeError("Missing / 未導入: " + ", ".join(missing) + " (README.md)")
    if b"libx265" not in sp.check_output(["ffmpeg", "-hide_banner", "-encoders"]):
        raise RuntimeError("FFmpeg needs libx265 / libx265 が必要です")


def verify(original, received):
    data, result = original.read_bytes(), received.read_bytes()
    start = data.find(result)
    if not data or len(result) < len(data) * 0.65 or start < 0 or start % PACKET:
        raise RuntimeError(f"TS mismatch or too short / TS不一致または不足 ({len(result)}/{len(data)})")
    if len(result) % PACKET or any(b != 0x47 for b in result[::PACKET]):
        raise RuntimeError("TS sync error / 同期エラー")
    # Ignore the incomplete GOP before the first independently decodable picture.
    frames = sp.check_output(["ffmpeg", "-nostdin", "-v", "fatal", "-f", "mpegts",
                              "-i", str(received), "-map", "0:v:0", "-fps_mode",
                              "passthrough", "-f", "framemd5", "-"], timeout=90)
    hashes = [s.split(b",")[-1] for s in frames.splitlines() if not s.startswith(b"#")]
    if len(hashes) < 100 or len(set(hashes)) < 50:
        raise RuntimeError("Too few moving frames / 動画の復元不足")
    print(f"PASS  {len(result)//PACKET} TS packets matched at packet {start//PACKET}"
          f" | {len(hashes)} decoded frames", flush=True)


def run(rate, camera, offline):
    check(offline)
    print(f"DVB-S2   {rate} kS/s   QPSK 3/4   Pilot ON   HEVC   RF OFF", flush=True)
    children = []
    with tempfile.TemporaryDirectory(prefix="dvbs2-") as folder:
        original, received = [Path(folder) / name for name in ("in.ts", "out.ts")]
        try:
            if offline:
                print("Encoding test pattern / テスト映像を生成中", flush=True)
                with original.open("wb") as out:
                    sp.run(encoder(rate, offline=True), stdout=out, check=True, timeout=120)
                stream = original.open("rb")
            else:
                source = sp.Popen(encoder(rate, camera), stdout=sp.PIPE)
                children.append(source)
                stream = source.stdout
            print("TS → IQ → TS   Waiting for sync / 同期待ち", flush=True)
            for tx in (True, False):
                # A separate descriptor keeps console messages out of IQ and TS.
                reader, writer = os.pipe()
                with stream, os.fdopen(writer, "wb") as dest:
                    child = sp.Popen(modem(rate, tx, writer), stdin=stream,
                                     stdout=sys.stderr, pass_fds=(writer,))
                    children.append(child)
                stream = os.fdopen(reader, "rb")
            if offline:
                with stream, received.open("wb") as out:
                    collector = sp.Popen(["cat"], stdin=stream, stdout=out)
                    children.append(collector)
                end = time.monotonic() + 150
                for child in children:
                    if child.wait(timeout=max(1, end-time.monotonic())):
                        raise RuntimeError(child.args[0] + " failed")
                verify(original, received)
            else:
                with stream:
                    player = sp.Popen(["ffplay", "-hide_banner", "-loglevel", "fatal",
                                       "-autoexit", "-sync", "video", "-noframedrop", "-window_title", "DVB-S2 RX | RF OFF",
                                       "-f", "mpegts", "-probesize", "100000",
                                       "-analyzeduration", "1500000", "-i", "pipe:0"], stdin=stream)
                children.append(player)
                while player.poll() is None:
                    for child in children[:-1]:
                        if child.poll() is not None:
                            raise RuntimeError(child.args[0] + " stopped")
                    time.sleep(.2)
                if player.returncode:
                    raise RuntimeError("ffplay failed")
        finally:
            for child in reversed(children):
                if child.poll() is None:
                    child.terminate()
            for child in children:
                try:
                    child.wait(timeout=1)
                except sp.TimeoutExpired:
                    child.kill()
                    child.wait()


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--sr", choices=RATES, type=int, default=333)
    group = p.add_mutually_exclusive_group()
    group.add_argument("--self-test", action="store_true", help="no camera or display required")
    group.add_argument("--camera", metavar="/dev/video0")
    args = p.parse_args()
    if args.camera and not (args.camera.startswith("/dev/video") and args.camera[10:].isdigit()):
        p.error("Expected /dev/videoN")
    signal.signal(signal.SIGTERM, lambda *_: sys.exit(143))
    try:
        run(args.sr, args.camera, args.self_test)
    except KeyboardInterrupt:
        return 130
    except (OSError, RuntimeError, sp.SubprocessError) as err:
        print("ERROR:", err, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
