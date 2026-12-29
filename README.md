<img width="1920" height="1080" alt="ループバック試験フローグラフ" src="https://github.com/user-attachments/assets/81aa09d7-4422-4c31-83bc-95b5f0bd1a8f" />


<img width="1366" height="768" alt="内蔵カメラ" src="https://github.com/user-attachments/assets/765662c8-eadd-401f-a929-0137662d2f91" />

<img width="1366" height="768" alt="Screenshot From 2026-12-29 13-43-24" src="https://github.com/user-attachments/assets/767a2542-6969-45c8-a0f6-f9821e05da8e" />
<img width="1366" height="768" alt="Screenshot From 2026-12-29 13-44-46" src="https://github.com/user-attachments/assets/89d0ccb9-27bf-4690-a52e-993ae9bfc9d7" />



# DVB-S2 Loopback

Try DVB-S2 on a Linux laptop before buying an SDR. No radio, aerial, network stream or RF transmission. The software passes complex samples through a local pipe. This is a standalone experiment, independent of any transceiver GUI.

**日本語** ｜ 手持ちのLinuxパソコンで、電波を出さずにDVB-S2を試せます。SDRやカメラがなくても自動試験と動画の受像ができます。既存の送受信GUIは変更しません。

## Quick start / 最初の試験

Extract the ZIP, open a terminal in this folder and run the following commands.  
ZIPを展開し、このREADMEがあるフォルダーで実行します。

```bash
chmod +x setup.sh run.sh
./setup.sh
./run.sh
```

If you already have FFmpeg with libx265, FFplay, Python 3 with Tk and **Igor Freire's dvbs2-tx and dvbs2-rx**, skip setup. Use the same Linux environment where those commands work.

Ubuntu/Debian向けの setup.sh は必要に応じて sudo apt で依存パッケージを追加します。既存の dvbs2-tx と dvbs2-rx が使えれば再利用します。無ければインターネットから [gr-dvbs2rx](https://github.com/igorauad/gr-dvbs2rx/tree/130c31576cfeebb1a5842b24ccaf4a561b6a9990) とサブモジュールを取得し、このフォルダー内の .build でビルドして .local に入れます。システムのGNU Radioモジュールを上書きしません。初回は時間とディスク容量が必要です。メモリの少ないPCでは JOBS=1 ./setup.sh としてください。インストール済みなら ./run.sh から始められます。

On Ubuntu/Debian setup.sh uses apt for prerequisites, reuses an existing modem or builds the pinned upstream version locally (.build and .local), then runs the 333 kS/s test. Use system Python and GNU Radio 3.10. A clean build requires network access. For alternative installations see [upstream instructions](https://github.com/igorauad/gr-dvbs2rx/blob/master/docs/installation.md).

## Controls / 操作

1. **Self-test / 自動試験** generates 25 seconds of moving video, compares recovered TS packets to the original and decodes the video. No display is needed in CLI mode. PASS が出れば復調後のTS照合と動画復号に成功です。
2. **Test pattern / テスト映像** shows the recovered moving pattern in FFplay. 同期と復号のため表示まで数秒〜数十秒かかります。125 kS/sでは特に時間がかかります。
3. **Camera / カメラ** reads /dev/video0 in uncompressed YUYV 1280×720 at 10 fps, then scales it. 同じカメラを使う他のアプリは先に終了してください。カメラ映像のファイル保存・外部送信は行いません。
4. **Stop / 停止** ends the current run. Choose a different symbol rate while stopped. Press q in FFplay or Ctrl+C in the CLI to quit.

### CLI / 端末だけで試す

```bash
./run.sh --self-test
./run.sh --self-test --sr 125
./run.sh --sr 333
./run.sh --camera /dev/video0 --sr 333
```

## Signal path / 信号経路

FFmpeg libx265 → MPEG-TS → dvbs2-tx (GNU Radio gr-dtv) → complex float IQ → dvbs2-rx (gr-dvbs2rx) → MPEG-TS → FFplay or verification. The two modem processes use file descriptors exclusively. Binary outputs are separate from diagnostic messages. No SDR firmware, Pluto, device drivers for radio hardware or antenna required.

| kS/s | H.265 video, 10 fps | Target video | TS mux rate |
|---:|---|---:|---:|
|333|640×360|300 kb/s|483541 bit/s|
|125|320×180|100 kb/s|181510 bit/s|

QPSK 3/4, normal FEC frames, pilot ON, roll-off 0.20, 2 samples/symbol, no audio. Each frame carries 48,328 data bits over 33,282 symbols. The self-test runs as fast as the host allows. The live source is paced, with buffering from FEC and playback. This ideal channel does not model frequency offset, RF noise or loss of lock. Passing is not a real-time performance guarantee.

両モードともH.265です。H.266、音声、RF送受信、雑音付加、周波数偏差の試験は含みません。シンボルレートは信号処理上の設定です。自動試験では実時間に合わせて待ちません。

## Verification / 検証内容

The finite stream loses some leading packets during acquisition and some trailing packets at shutdown. PASS requires at least 65% of the original bytes, one contiguous byte-exact match of the **entire recovered interval**, aligned 188-byte packets with sync bytes, at least 100 decoded frames and 50 distinct frame hashes. Temporary self-test TS files are removed on exit. No encoder-only fallback.

初期同期前と終端の未処理部分を除き、復元された全区間を元のTSとバイト単位で照合します。単に映像が出ただけでは合格になりません。自動試験でのみ一時ファイルを使います。

Measured on Debian 13 x86-64 with GNU Radio 3.10.12, locally compiled gr-dvbs2rx 130c315 and FFmpeg. Results vary with decoder batching and versions.

| Test | Matching TS packets | Decoded frames |
|---|---:|---:|
|333 kS/s|7196|224|
|125 kS/s|2055|170|

Live test pattern exercised with the SDL dummy driver. Physical camera, visual GUI, clean setup builds, Ubuntu and ARM remain to be verified. 実カメラ、GUI目視、新規環境での一括ビルド、UbuntuとARMは未検証です。

## Troubleshooting / 困ったとき

- Test without the GUI first. Try ./run.sh --self-test and read the first error. Unit tests use python3 -m unittest.
- Missing dvbs2-tx or dvbs2-rx means the modem tools need installing. GNU Radio alone is insufficient. See [upstream loopback examples](https://github.com/igorauad/gr-dvbs2rx/blob/master/docs/usage.md).
- Check camera formats with v4l2-ctl -d /dev/video0 --list-formats-ext (v4l-utils). The test pattern works without a camera. A different device number can be passed on the command line.
- If the first GOP is incomplete, wait for the next keyframe. Stopping a pipe may print Broken pipe. If this happens during startup, check the preceding error.
- To try the local build again after moving the folder, rebuild in a fresh extraction. Keep the .local directory with the application.

## Licence

GPL-3.0-or-later. See LICENSE. GNU Radio, gr-dvbs2rx and FFmpeg are separate dependencies and retain their own licences. Thanks to the GNU Radio, gr-dvbs2rx and FFmpeg developers.

## Building gr-dvbs2 (Optional)
## gr-dvbs2 のビルド手順（任意）

The following instructions describe how to build
Ron Economos' gr-dvbs2 transmitter module from source.

Ron Economos氏によるDVB-S2送信モジュールの
ソースコードからのビルド手順です。

### 1. Install dependencies / 依存パッケージのインストール

```bash
sudo apt update
sudo apt install -y git cmake build-essential \
    gnuradio gnuradio-dev python3-dev pybind11-dev
```

### 2. Download and build / ダウンロードとビルド

```bash
cd ~
git clone https://github.com/drmpeg/gr-dvbs2.git
cd gr-dvbs2
mkdir build
cd build
cmake ..
make -j2
sudo make install
sudo ldconfig
```

### 3. Start GNU Radio Companion / 起動

```bash
gnuradio-companion
```

### Notes / 注意事項

This module is optional for the command-line
loopback test provided in this repository.

The dvbs2-tx and dvbs2-rx applications are
provided by Igor Freire's gr-dvbs2rx project.

本リポジトリのコマンドラインによるループバック試験では、
gr-dvbs2の追加インストールは必須ではありません。

初めて試す方は、まずsetup.shを実行してください。

Please check GNU Radio version compatibility
before building.

ビルド前にGNU Radioのバージョンとの互換性を
確認してください。

### Original repositories / 開発元

- https://github.com/drmpeg/gr-dvbs2
- https://github.com/igorauad/gr-dvbs2rx

## Building gr-dvbs2rx (Required)
## gr-dvbs2rx のビルド手順（必須モジュール）

This project requires gr-dvbs2rx by Igor Freire.
It provides both dvbs2-tx and dvbs2-rx applications.

本プロジェクトでは Igor Freire氏の
gr-dvbs2rx が必須です。
送信・受信双方のアプリケーションを提供します。

If setup.sh completes successfully, manual building
is unnecessary.

setup.sh が正常に完了した場合、
以下の手動ビルドは不要です。

### 1. Install dependencies / 依存パッケージ

```bash
sudo apt update
sudo apt install -y \
    git \
    build-essential \
    cmake \
    doxygen \
    gnuradio \
    gnuradio-dev \
    graphviz \
    libsndfile1-dev \
    libspdlog-dev \
    pkg-config \
    pybind11-dev \
    python3-packaging \
    python3-tk \
    ffmpeg
```

### 2. Download / ダウンロード

```bash
cd ~
git clone --recursive https://github.com/igorauad/gr-dvbs2rx.git
cd gr-dvbs2rx
```

### 3. Build / ビルド

```bash
mkdir build
cd build
cmake ..
make -j2
```

### 4. Test / テスト

```bash
ctest --output-on-failure
```

### 5. Install / インストール

```bash
sudo make install
sudo ldconfig
```

### 6. Verification / 動作確認

```bash
dvbs2-tx --help
dvbs2-rx --help
```

Both commands should display their help messages.

両方のコマンドでヘルプが表示されることを
確認してください。

### Upstream repository / 開発元

https://github.com/igorauad/gr-dvbs2rx

