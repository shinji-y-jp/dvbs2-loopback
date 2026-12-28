#!/usr/bin/env python3
"""Small Linux desktop launcher. The modem also works without this UI."""
# SPDX-License-Identifier: GPL-3.0-or-later
import os
from pathlib import Path
import signal
import subprocess
import sys
import tkinter as tk
from tkinter import ttk

HERE = Path(__file__).resolve().parent
JA = (os.getenv("LC_ALL") or os.getenv("LANG", "")).startswith("ja")


def loc(ja, en):
    return ja if JA else en


class App:
    def __init__(self, root):
        self.root = root
        self.proc = None
        self.stopping = False
        self.closing = False
        root.title("DVB-S2 Loopback")
        root.configure(bg="#10283b")
        root.columnconfigure(0, weight=1)
        root.rowconfigure(2, weight=1)
        header = tk.Frame(root, bg="#10283b", padx=20, pady=13)
        header.grid(sticky="ew")
        tk.Label(header, text="DVB-S2   /   LOOPBACK", bg="#10283b", fg="white",
                 font=("Sans", 16, "bold")).pack(side="left")
        tk.Label(header, text=loc("●  電波送信なし", "●  RF OFF"), bg="#10283b",
                 fg="#74ebc2", font=("Sans", 11, "bold")).pack(side="right")
        ctrl = ttk.Frame(root, padding=(20, 14))
        ctrl.grid(sticky="ew")
        self.rate = ttk.Combobox(ctrl, values=("333", "125"), state="readonly", width=6)
        self.rate.current(0)
        self.rate.grid(row=0, column=0, sticky="w")
        ttk.Label(ctrl, text="kS/s       QPSK  3/4     •     Pilot ON     •     H.265").grid(
            row=0, column=1, columnspan=3, sticky="w")
        self.buttons = []
        for i, (text, args) in enumerate([
            (loc("自動試験", "Self-test"), ["--self-test"]),
            (loc("テスト映像", "Test pattern"), []),
            (loc("カメラ", "Camera"), ["--camera", "/dev/video0"])]):
            btn = ttk.Button(ctrl, text=text, command=lambda a=args: self.start(a), padding=9)
            btn.grid(row=1, column=i, sticky="ew", padx=(0, 6), pady=(12, 0))
            ctrl.columnconfigure(i, weight=1)
            self.buttons.append(btn)
        self.stop = ttk.Button(ctrl, text=loc("停止", "Stop"), state="disabled",
                               command=self.cancel, padding=9)
        self.stop.grid(row=1, column=3, sticky="ew", pady=(12, 0))
        self.log = tk.Text(root, bg="#10283b", fg="#d5eff5", padx=20, pady=12,
                           wrap="word", width=70, height=9, relief="flat", font=("Monospace", 10))
        self.log.grid(sticky="nsew")
        self.write(loc("まず「自動試験」でTSの一致と映像復号を確認してください。\n",
                       "Start with Self-test to check TS integrity and video decoding.\n") +
                   loc("映像表示まで数秒〜数十秒かかります。カメラは /dev/video0 です。",
                       "Allow several seconds for video. Camera uses /dev/video0."))
        root.protocol("WM_DELETE_WINDOW", self.close)

    def write(self, s):
        self.log.configure(state="normal")
        self.log.insert("end", s)
        if int(self.log.index("end").split(".")[0]) > 150:
            self.log.delete("1.0", "50.0")
        self.log.see("end")
        self.log.configure(state="disabled")

    def start(self, args):
        if self.proc:
            return
        self.stopping = False
        self.write("\n\n")
        self.proc = subprocess.Popen(
            [sys.executable, "-u", str(HERE / "loopback.py"), "--sr", self.rate.get(), *args],
            stdout=subprocess.PIPE, stderr=subprocess.STDOUT, start_new_session=True)
        os.set_blocking(self.proc.stdout.fileno(), False)
        self.rate.configure(state="disabled")
        for btn in self.buttons:
            btn.configure(state="disabled")
        self.stop.configure(state="normal")
        self.poll()

    def poll(self):
        data = self.proc.stdout.read(65536)
        if data:
            self.write(data.decode(errors="replace"))
        code = self.proc.poll()
        if code is None or data:
            self.root.after(120, self.poll)
            return
        self.proc.stdout.close()
        self.proc = None
        if self.closing:
            self.root.destroy()
            return
        self.stop.configure(state="disabled")
        self.rate.configure(state="readonly")
        for btn in self.buttons:
            btn.configure(state="normal")
        if self.stopping or code == 0:
            self.write(loc("\n終了\n", "\nStopped\n"))
        else:
            self.write(loc("\nエラー。上の表示を確認してください。\n", "\nCheck the errors above.\n"))

    def cancel(self):
        if self.proc and self.proc.poll() is None:
            self.stopping = True
            try:
                os.killpg(self.proc.pid, signal.SIGTERM)
            except ProcessLookupError:
                pass

    def close(self):
        if self.proc:
            self.closing = True
            self.cancel()
        else:
            self.root.destroy()


if __name__ == "__main__":
    window = tk.Tk()
    App(window)
    window.mainloop()
