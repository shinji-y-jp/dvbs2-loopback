<img width="1920" height="1080" alt="ループバック試験フローグラフ" src="https://github.com/user-attachments/assets/81aa09d7-4422-4c31-83bc-95b5f0bd1a8f" />


<img width="1366" height="768" alt="内蔵カメラ" src="https://github.com/user-attachments/assets/765662c8-eadd-401f-a929-0137662d2f91" />

<img width="1366" height="768" alt="Screenshot From 2026-12-29 13-43-24" src="https://github.com/user-attachments/assets/767a2542-6969-45c8-a0f6-f9821e05da8e" />
<img width="1366" height="768" alt="Screenshot From 2026-12-29 13-44-46" src="https://github.com/user-attachments/assets/89d0ccb9-27bf-4690-a52e-993ae9bfc9d7" />

<img width="1366" height="768" alt="Screenshot From 2026-12-29 17-20-41" src="https://github.com/user-attachments/assets/82b2a836-f766-495b-b2a7-9b8a58df99e8" />

<img width="1366" height="768" alt="Screenshot From 2026-12-30 06-47-59" src="https://github.com/user-attachments/assets/66a409f2-0048-49d1-bf30-0957c235d061" />


# DVB-S2 Software Loopback

## H.265 / HEVC and H.266 / VVC

**Experience Digital Amateur Television (DATV) on a standard Linux computer.**

**汎用Linuxパソコンでデジタルアマチュアテレビ（DATV）を体験できます。**

- No SDR required / SDR不要
- No antenna required / アンテナ不要
- No RF transmission / 電波送信なし
- No special firmware required / 特殊ファームウェア不要
- No dedicated video encoding hardware required / 専用映像エンコーダー不要
- No Raspberry Pi required / Raspberry Pi不要
- No camera required for test patterns / テスト映像ではカメラ不要

The entire transmission and reception process runs in software on a single Linux computer.

This project demonstrates DVB-S2 modulation and demodulation using GNU Radio, together with H.265 and H.266 video compression.

Linuxパソコン1台の中で、映像圧縮、DVB-S2変調、復調、映像復号、受像までをソフトウェアで実行します。

SDRを購入する前にDVB-S2の動作を体験できます。

---

## Contents / 目次

- [H.265 demonstration / H.265受像例](#hevc)
- [H.266 demonstration / H.266受像例](#vvc)
- [Software configuration / ソフトウェア構成](#configuration)
- [Download / ダウンロード](#download)
- [GNU Radio installation / GNU Radioの導入](#installation)
- [H.265 loopback / H.265ループバック試験](#h265test)
- [Building VVenC / VVenCのビルド](#vvenc)
- [H.266 loopback / H.266ループバック試験](#h266test)
- [DVB-S2 parameters / DVB-S2設定](#parameters)
- [Experimental results / 実験結果](#results)
- [Troubleshooting / トラブルシューティング](#troubleshooting)
- [References / 参考資料](#references)

---

<a id="hevc"></a>
## 1. H.265 / HEVC Software Loopback

<img width="1366" height="768" alt="H.265 DVB-S2 software loopback using the built-in camera" src="https://github.com/user-attachments/assets/765662c8-eadd-401f-a929-0137662d2f91" />

H.265 DVB-S2 software loopback using the built-in camera of a Linux laptop.

Linuxノートパソコンの内蔵カメラを使用したH.265 DVB-S2ソフトウェアループバック試験です。

| Parameter | Setting |
|---|---|
| Operating system | Ubuntu 26.04.1 LTS |
| Architecture | x86-64 |
| Video codec | H.265 / HEVC |
| Encoder | FFmpeg libx265 |
| Modulation | QPSK |
| FEC | 3/4 |
| Symbol rate | 333 kS/s |
| Pilot | ON |
| RF transmission | OFF |

---

<a id="vvc"></a>
## 2. H.266 / VVC Software Loopback

### Successful H.266 DVB-S2 reception

### H.266 DVB-S2 受像成功

<img width="1366" height="768" alt="H.266 DVB-S2 software loopback successfully displaying the recovered camera video" src="https://github.com/user-attachments/assets/89d0ccb9-27bf-4690-a52e-993ae9bfc9d7" />

**Experiment date: 29 December 2026**

H.266/VVC video encoding and decoding, together with DVB-S2 modulation and demodulation, were successfully demonstrated on a standard Linux laptop.

The built-in camera was used as the video source.

Both video encoding and decoding were performed entirely in software on a general-purpose CPU.

汎用Linuxノートパソコンで、H.266/VVC映像圧縮・復号とDVB-S2変調・復調を組み合わせた受像に成功しました。

映像入力にはノートパソコンの内蔵カメラを使用しています。

映像のエンコードとデコードは、汎用CPU上のソフトウェアで実行しています。

### Experimental configuration / 実験環境

| Parameter | Setting |
|---|---|
| Computer | NEC VersaPro |
| Operating system | Ubuntu 26.04.1 LTS |
| Architecture | x86-64 |
| SIMD | AVX2 |
| Memory | 16 GB |
| Video source | Built-in camera |
| Video codec | H.266 / VVC |
| Encoder | Fraunhofer VVenC 1.15.0-dev |
| Decoder | FFmpeg 8.0.1 native VVC decoder |
| Resolution | 640 × 480 |
| Frame rate | 5 fps |
| Preset | faster |
| QP | 35 |
| Modulation | QPSK |
| FEC | 3/4 |
| Symbol rate | 333 kS/s |
| Pilot | ON |
| RF transmission | OFF |

### Encoder statistics / エンコード実測値

<img width="1366" height="768" alt="VVenC encoding statistics during the H.266 DVB-S2 loopback experiment" src="https://github.com/user-attachments/assets/767a2542-6969-45c8-a0f6-f9821e05da8e" />

| Measurement | Result |
|---|---:|
| Encoder elapsed time | 39 min 55 sec |
| Encoded frames | 11,930 |
| Average encoding speed | 5.0 fps |
| Average video bitrate | 76.26 kbps |

The recovered picture was visible approximately 40 minutes after starting the encoder.

Some PPS-related decoder warnings were observed during startup. Video reception subsequently succeeded.

エンコード開始から約40分経過した時点でも受像を確認しました。

起動時にPPS関連の警告が発生しましたが、その後、映像を受像しています。

These observations do not establish zero frame loss or end-to-end latency.

全フレームの無欠落や映像遅延については、別途測定が必要です。

---

<a id="configuration"></a>
## 3. Software configuration / ソフトウェア構成

### H.265 DVB-S2

```text
Built-in camera / Test pattern
              |
              v
       FFmpeg libx265
              |
              v
           MPEG-TS
              |
              v
          dvbs2-tx
              |
              v
       Complex IQ samples
          Local pipe
              |
              v
          dvbs2-rx
              |
              v
           MPEG-TS
              |
              v
           FFplay
              |
              v
           Display
```

### H.266 DVB-S2

```text
Built-in camera / Test pattern
              |
              v
            FFmpeg
              |
              v
       YUV420P raw video
              |
              v
       Fraunhofer VVenC
              |
              v
          H.266 / VVC
              |
              v
       FFmpeg MPEG-TS
              |
              v
          dvbs2-tx
              |
              v
       Complex IQ samples
          Local pipe
              |
              v
          dvbs2-rx
              |
              v
           MPEG-TS
              |
              v
      FFplay VVC decoder
              |
              v
           Display
```

All IQ samples are transferred through local software pipes.

No SDR hardware or RF connection is involved.

IQ信号はパソコン内部のパイプを通して受け渡されます。

SDRや無線回線は使用しません。

### GNU Radio Companion

<img width="1920" height="1080" alt="DVB-S2 GNU Radio Companion loopback flowgraph" src="https://github.com/user-attachments/assets/81aa09d7-4422-4c31-83bc-95b5f0bd1a8f" />

[GNU Radio Companion flowgraph / フローグラフ](./dvbs2_loopback.grc)

The flowgraph is provided for reference.

The Python applications can be executed without opening GNU Radio Companion.

フローグラフは参考資料として掲載しています。

Pythonアプリケーションの実行時にGNU Radio Companionを起動する必要はありません。

---

## 4. Files / ファイル構成

| File | Description |
|---|---|
| `README.md` | Documentation / 説明書 |
| `setup.sh` | Installation script / セットアップ |
| `run.sh` | H.265 launcher / H.265起動 |
| `app.py` | H.265 graphical user interface |
| `loopback.py` | H.265 DVB-S2 loopback |
| `h266_live.py` | H.266 video loopback |
| `h266_dvbs2.py` | H.266 MPEG-TS and DVB-S2 loopback |
| `dvbs2_loopback.grc` | GNU Radio Companion flowgraph |
| `test_loopback.py` | Unit tests |
| `README_installation_guide_on_Ubuntu_26_04_1_LTS.md` | Detailed installation guide |

The H.265 application provides both GUI and command-line operation.

The H.266 experimental applications currently use the command line.

H.265版はGUIおよびコマンドラインに対応しています。

H.266実験版は現在コマンドラインで操作します。

---

<a id="download"></a>
## 5. Download / ダウンロード

### Option A: Download ZIP

[Download the latest source code](https://github.com/shinji-y-jp/dvbs2-loopback/archive/refs/heads/main.zip)

Download and extract the ZIP archive.

Open a terminal in the extracted directory containing `setup.sh` and `run.sh`.

ZIPファイルをダウンロードして展開してください。

`setup.sh` と `run.sh` があるフォルダーで端末を開いてください。

最新版のH.266スクリプトを使用する場合は、上記のmainブランチ全体をダウンロードしてください。

### Option B: Git clone

```bash
sudo apt update
sudo apt install -y git

cd ~

git clone https://github.com/shinji-y-jp/dvbs2-loopback.git

cd ~/dvbs2-loopback
```

### Update an existing Git installation

### Gitで取得したソースコードの更新

```bash
cd ~/dvbs2-loopback

git pull --ff-only
```

---

<a id="installation"></a>
## 6. GNU Radio and modem installation

## GNU RadioおよびDVB-S2モデムの導入

### Recommended environment / 推奨環境

- Ubuntu 26.04.1 LTS
- Linux x86-64
- GNU Radio 3.10
- Python 3
- FFmpeg
- FFplay
- FFprobe
- gr-dvbs2rx
- VVenC for H.266 experiments

### Automatic installation / 自動インストール

Run the following commands in the project directory.

プロジェクトのフォルダーで以下を実行してください。

```bash
chmod +x setup.sh run.sh

./setup.sh
```

The installation script checks for existing installations of:

- `dvbs2-tx`
- `dvbs2-rx`

If available, the existing modem commands are reused.

Otherwise, the required packages are installed and gr-dvbs2rx is built locally.

既にDVB-S2送受信コマンドがインストールされている場合は、それを再利用します。

未導入の場合は必要なパッケージをインストールし、gr-dvbs2rxをローカルビルドします。

### Local installation directories

```text
.build/
.local/
```

The modem is installed locally in the project directory.

Keep the `.local` directory together with the application.

モデムはプロジェクトフォルダー内にローカルインストールされます。

`.local` フォルダーは削除しないでください。

For computers with limited memory:

メモリ容量の少ないパソコンでは以下を実行してください。

```bash
JOBS=1 ./setup.sh
```

The installation script automatically performs an H.265 DVB-S2 self-test.

セットアップ終了時にH.265 DVB-S2自動試験を実行します。

**Note: VVenC must be installed separately for H.266.**

**注意：H.266を使用する場合は、別途VVenCのビルドが必要です。**

### Detailed installation guide

### 詳細インストールガイド

[Ubuntu 26.04.1 LTS Installation Guide](./README_installation_guide_on_Ubuntu_26_04_1_LTS.md)

The detailed guide includes:

- GNU Radio installation
- gr-dvbs2rx installation
- gr-dvbs2 installation
- cpu_features submodule
- Boost compatibility
- Build and installation verification

詳細なビルド手順については上記ガイドを参照してください。

### Required modem software / 必須モジュール

[gr-dvbs2rx by Igor Freire](https://github.com/igorauad/gr-dvbs2rx)

This project provides both `dvbs2-tx` and `dvbs2-rx`.

The transmitter uses GNU Radio's built-in gr-dtv blocks.

送信および受信の両方のコマンドを提供します。

### Optional transmitter module / 任意モジュール

[gr-dvbs2 by Ron Economos](https://github.com/drmpeg/gr-dvbs2)

This additional transmitter module is optional for the loopback applications provided here.

本リポジトリのループバック試験では、この追加モジュールのインストールは必須ではありません。

---

<a id="h265test"></a>
## 7. H.265 DVB-S2 Loopback

## H.265 DVB-S2ループバック試験

### 7.1 GUI operation / GUI起動

```bash
./run.sh
```

| Button | Function |
|---|---|
| Self-test / 自動試験 | Verify DVB-S2 transmission and reception |
| Test pattern / テスト映像 | Display recovered moving video |
| Camera / カメラ | Display recovered camera video |
| Stop / 停止 | Stop the current experiment |

Start with 333 kS/s.

最初は333 kS/sで試験してください。

### 7.2 Self-test / 自動試験

333 kS/s

```bash
./run.sh --self-test
```

125 kS/s

```bash
./run.sh --self-test --sr 125
```

A successful test displays `PASS`.

試験に成功すると `PASS` が表示されます。

### 7.3 Test pattern / テスト映像

333 kS/s

```bash
./run.sh --sr 333
```

125 kS/s

```bash
./run.sh --sr 125
```

### 7.4 Built-in camera / 内蔵カメラ

333 kS/s

```bash
./run.sh --camera /dev/video0 --sr 333
```

125 kS/s

```bash
./run.sh --camera /dev/video0 --sr 125
```

### H.265 video settings

| Parameter | 333 kS/s | 125 kS/s |
|---|---:|---:|
| Resolution | 640 × 360 | 320 × 180 |
| Frame rate | 10 fps | 10 fps |
| Target video bitrate | 300 kbps | 100 kbps |
| TS mux rate | 483541 bps | 181510 bps |
| Encoder | libx265 | libx265 |

Press `q` in FFplay or `Ctrl+C` in the terminal to stop.

終了するにはFFplayで `q`、または端末で `Ctrl+C` を押してください。

---

<a id="vvenc"></a>
## 8. Downloading and building VVenC

## VVenCのダウンロードとビルド

VVenC is an open-source H.266/VVC encoder developed by Fraunhofer HHI.

VVenCはFraunhofer HHIが開発したオープンソースのH.266/VVCエンコーダーです。

Official repository:

https://github.com/fraunhoferhhi/vvenc

Official build instructions:

https://github.com/fraunhoferhhi/vvenc/wiki/Build

### 8.1 Install dependencies / 依存パッケージの導入

```bash
sudo apt update

sudo apt install -y \
    git \
    build-essential \
    cmake \
    pkg-config \
    python3 \
    ffmpeg \
    v4l-utils
```

### 8.2 Download VVenC / VVenCのダウンロード

```bash
mkdir -p ~/src

cd ~/src

git clone https://github.com/fraunhoferhhi/vvenc.git

cd ~/src/vvenc
```

If the repository already exists, skip the clone command.

既にダウンロード済みの場合はgit cloneを省略してください。

### 8.3 Configure the build / ビルド設定

```bash
cd ~/src/vvenc

cmake -S . -B build \
    -DCMAKE_BUILD_TYPE=Release \
    -DBUILD_SHARED_LIBS=OFF
```

### 8.4 Build VVenC / コンパイル

```bash
cmake --build build --parallel 4
```

For computers with limited memory:

メモリ容量の少ないパソコンの場合は以下を実行してください。

```bash
cmake --build build --parallel 2
```

### 8.5 Verify the executable / 実行ファイルの確認

```bash
ls -lh ~/src/vvenc/bin/release-static/vvencapp
```

```bash
~/src/vvenc/bin/release-static/vvencapp --help
```

The encoder version and available command-line options should be displayed.

エンコーダーのバージョンと利用可能なオプションが表示されればビルド成功です。

If the executable is in a different directory, locate it with:

実行ファイルの場所が異なる場合は以下で確認してください。

```bash
find ~/src/vvenc -type f -name vvencapp -executable
```

### 8.6 Optional PATH configuration / PATH設定（任意）

```bash
export PATH="$HOME/src/vvenc/bin/release-static:$PATH"
```

```bash
vvencapp --help
```

To make this PATH setting permanent:

PATH設定を永続化する場合は以下を実行してください。

```bash
echo 'export PATH="$HOME/src/vvenc/bin/release-static:$PATH"' >> ~/.bashrc

source ~/.bashrc
```

The H.266 Python scripts also search for `vvencapp` under:

```text
~/src/vvenc/bin/release*/
```

Therefore, a system-wide installation is generally unnecessary when using the directory structure described above.

今回のディレクトリ構成ではPythonスクリプトがVVenCの実行ファイルを自動検索するため、通常はシステム全体へのインストールは不要です。

### 8.7 Verify FFmpeg VVC support

### FFmpegのH.266対応確認

```bash
ffmpeg -version
```

```bash
ffmpeg -hide_banner -decoders | grep -i vvc
```

```bash
ffmpeg -hide_banner -demuxers | grep -i vvc
```

```bash
ffmpeg -hide_banner -bsfs | grep setts
```

Check that the native VVC decoder and raw VVC demuxer are available.

VVCデコーダーおよびraw VVCデマルチプレクサが使用できることを確認してください。

Example:

```text
V....D vvc    VVC (Versatile Video Coding)
```

The experimental environment used FFmpeg 8.0.1 with its native VVC decoder.

A separate VVdeC installation was not required in this environment.

今回の実験環境ではFFmpeg 8.0.1内蔵のVVCデコーダーを使用しています。

VVdeCの追加インストールは不要でした。

Older FFmpeg installations may lack the necessary VVC or MPEG-TS support.

古いFFmpegではH.266やMPEG-TSへの対応が不足している場合があります。

---

<a id="h266test"></a>
## 9. H.266 / VVC Loopback experiments

## H.266ループバック試験

Two Python applications are provided.

2種類のPythonアプリケーションを使用します。

| Application | Function |
|---|---|
| `h266_live.py` | H.266 encoding and decoding |
| `h266_dvbs2.py` | H.266, MPEG-TS and DVB-S2 modulation/demodulation |

Run the following commands in the directory containing both Python scripts.

以下のコマンドは2本のPythonスクリプトがあるフォルダーで実行してください。

For a Git clone installation:

Git cloneで取得した場合は以下のフォルダーに移動してください。

```bash
cd ~/dvbs2-loopback
```

---

### 9.1 H.266 video loopback without DVB-S2

### H.266映像単独ループバック試験

This first experiment verifies H.266 encoding and decoding without MPEG-TS or DVB-S2 processing.

最初にMPEG-TSやDVB-S2を介さず、H.266のエンコードとデコードを確認します。

```text
Camera
   |
   v
FFmpeg
   |
   v
VVenC
   |
   v
H.266
   |
   v
FFplay
```

#### Test pattern / テスト映像

```bash
python3 h266_live.py --test
```

#### Built-in camera / 内蔵カメラ

```bash
python3 h266_live.py
```

#### Specify another camera / 別のカメラを指定

```bash
python3 h266_live.py --device /dev/video2
```

#### Specify camera format / カメラ形式の指定

```bash
python3 h266_live.py \
    --device /dev/video0 \
    --size 1280x720 \
    --format yuyv422
```

#### Specify the encoder manually / エンコーダーの直接指定

```bash
python3 h266_live.py \
    --encoder ~/src/vvenc/bin/release-static/vvencapp
```

#### Help / ヘルプ

```bash
python3 h266_live.py --help
```

The default video configuration is:

標準映像設定は以下のとおりです。

| Parameter | Setting |
|---|---|
| Resolution | 640 × 480 |
| Frame rate | 5 fps |
| Input pixel format to VVenC | YUV420P |
| Encoder | VVenC |
| Preset | faster |
| QP | 35 |
| Decoder | FFplay native VVC |
| MPEG-TS | No |
| DVB-S2 | No |

---

### 9.2 H.266 MPEG-TS loopback

### H.266 MPEG-TSループバック試験

This experiment adds MPEG-TS multiplexing and demultiplexing.

DVB-S2 modulation and demodulation are bypassed.

MPEG-TSの多重化と分離を追加した試験です。

DVB-S2変調・復調は行いません。

#### Automatic test / 自動試験

```bash
python3 h266_dvbs2.py --ts-only --self-test
```

#### 125 kS/s equivalent TS mux rate

#### SR 125k相当のTSレートで自動試験

```bash
python3 h266_dvbs2.py \
    --ts-only \
    --self-test \
    --sr 125
```

#### Moving test pattern / テスト映像

```bash
python3 h266_dvbs2.py --ts-only --test
```

#### Built-in camera / 内蔵カメラ

```bash
python3 h266_dvbs2.py --ts-only
```

A successful self-test should decode all 200 frames.

自動試験では200フレームすべての復号を確認します。

---

### 9.3 H.266 DVB-S2 self-test

### H.266 DVB-S2自動試験

This experiment includes DVB-S2 modulation and demodulation.

DVB-S2変調・復調を含む自動試験です。

#### SR 333 kS/s

```bash
python3 h266_dvbs2.py --self-test
```

#### SR 125 kS/s

```bash
python3 h266_dvbs2.py --self-test --sr 125
```

The test generates 200 video frames, equivalent to 40 seconds at 5 fps.

The recovered MPEG-TS stream is compared with the original stream.

200フレーム、5fpsで40秒分のテスト映像を生成します。

復調されたMPEG-TSデータを元のデータと比較し、映像の復号を確認します。

A successful test displays:

```text
PASS
```

The self-test does not require a physical camera or graphical display.

自動試験にはカメラやグラフィカルディスプレイは不要です。

---

### 9.4 H.266 DVB-S2 test pattern

### H.266 DVB-S2テスト映像

#### SR 333 kS/s

```bash
python3 h266_dvbs2.py --test
```

#### SR 125 kS/s

```bash
python3 h266_dvbs2.py --test --sr 125
```

---

### 9.5 H.266 DVB-S2 live camera

### H.266 DVB-S2内蔵カメラ試験

#### SR 333 kS/s

```bash
python3 h266_dvbs2.py
```

Equivalent command:

```bash
python3 h266_dvbs2.py --sr 333
```

#### SR 125 kS/s

```bash
python3 h266_dvbs2.py --sr 125
```

#### Specify another camera / 別のカメラを指定

```bash
python3 h266_dvbs2.py \
    --device /dev/video2 \
    --sr 333
```

#### Specify camera format / カメラ形式の指定

```bash
python3 h266_dvbs2.py \
    --device /dev/video0 \
    --size 1280x720 \
    --format yuyv422 \
    --sr 333
```

#### Change QP / QPの変更

```bash
python3 h266_dvbs2.py --sr 125 --qp 40
```

A higher QP generally reduces the video bitrate and image quality.

A lower QP generally increases the video bitrate and image quality.

QPを大きくすると一般に映像ビットレートが低下し、画質も低下します。

QPを小さくすると一般に画質が向上し、映像ビットレートが増加します。

The encoder operates in constant-QP mode. The actual bitrate depends on the video content.

固定QP方式のため、実際の映像ビットレートは被写体や動きによって変化します。

When using 125 kS/s, ensure that sufficient capacity remains for MPEG-TS overhead and bitrate variations.

125 kS/sではMPEG-TSのオーバーヘッドと映像ビットレートの変動に注意してください。

#### Help / ヘルプ

```bash
python3 h266_dvbs2.py --help
```

#### Stop / 終了

Press `q` in FFplay or `Ctrl+C` in the terminal.

FFplayで `q`、または端末で `Ctrl+C` を押してください。

---

### 9.6 Recommended testing sequence

### 推奨試験順序

| Step | Command | Purpose |
|---:|---|---|
| 1 | `python3 h266_live.py --test` | H.266 codec |
| 2 | `python3 h266_live.py` | Live camera |
| 3 | `python3 h266_dvbs2.py --ts-only --self-test` | MPEG-TS |
| 4 | `python3 h266_dvbs2.py --self-test` | DVB-S2 verification |
| 5 | `python3 h266_dvbs2.py --test` | DVB-S2 test picture |
| 6 | `python3 h266_dvbs2.py` | DVB-S2 live camera |
| 7 | `python3 h266_dvbs2.py --sr 125` | Low symbol rate experiment |

Complete each step before proceeding to the next.

各段階の動作を確認してから次の試験に進んでください。

---

<a id="parameters"></a>
## 10. DVB-S2 parameters / DVB-S2設定

| Parameter | Setting |
|---|---|
| Modulation | QPSK |
| Code rate | 3/4 |
| FEC frame | Normal |
| Pilot | ON |
| Roll-off | 0.20 |
| Samples per symbol | 2 |
| IQ format | Complex float 32 |
| Audio | None |
| RF transmission | OFF |

### Transport stream capacity

| Symbol rate | TS mux rate |
|---|---:|
| 333 kS/s | 483541 bps |
| 125 kS/s | 181510 bps |

Each physical layer frame carries 48,328 transport stream data bits over 33,282 symbols.

The transport stream rate is calculated as follows.

```text
TS bitrate = Symbol rate × 48328 / 33282
```

### H.265 and H.266 comparison

| Parameter | H.265 | H.266 |
|---|---|---|
| Encoder | libx265 | VVenC |
| Decoder | FFplay | FFplay |
| Resolution at 333 kS/s | 640 × 360 | 640 × 480 |
| Resolution at 125 kS/s | 320 × 180 | 640 × 480 |
| Frame rate | 10 fps | 5 fps |
| Rate control | Target bitrate | Constant QP |
| Default QP | — | 35 |
| GUI | Yes | No |
| Command line | Yes | Yes |
| SDR required | No | No |

These configurations use different resolutions, frame rates and rate-control methods. They are not a controlled codec efficiency comparison.

解像度、フレームレート、レート制御方式が異なるため、両者の圧縮性能を直接比較するための試験ではありません。

---

<a id="results"></a>
## 11. Experimental results / 実験結果

### 11.1 H.266 encoding benchmark

### H.266エンコード単体性能

Measured on an x86-64 Linux laptop with AVX2.

| Parameter | Result |
|---|---:|
| Resolution | 640 × 480 |
| Frame rate | 5 fps |
| Input frames | 50 |
| Video duration | 10 seconds |
| Encoding time | 0.670 seconds |
| Encoding speed | 74.627 fps |
| Real-time factor | 14.9× |
| Average bitrate | 71.98 kbps |
| Y-PSNR | 41.734 dB |
| YUV-PSNR | 42.037 dB |
| Compressed file size | 88 KiB |

### 11.2 H.266 decoding benchmark

### H.266デコード単体性能

| Parameter | Result |
|---|---:|
| Decoder | FFmpeg 8.0.1 native VVC |
| Decoded frames | 50 |
| Video duration | 10 seconds |
| FFmpeg reported speed | 167× |
| Total wall-clock time | 0.183 seconds |

These are short file-based benchmarks.

The reported processing speed does not represent live video latency.

ファイルを使用した短時間の処理性能測定です。

処理速度はライブ映像の遅延時間を示すものではありません。

### 11.3 CPU utilisation

### CPU使用率

The following values were observed using htop on the same Linux laptop.

同一Linuxノートパソコン上でhtopを使用して観測しました。

| Experiment | Overall CPU utilisation |
|---|---:|
| H.265 DVB-S2 software loopback | Approximately 2.2% |
| H.266 video loopback | Approximately 6.9% |
| H.266 DVB-S2 software loopback | Approximately 9.0% |

The H.266 DVB-S2 experiment included simultaneous video encoding, modulation, demodulation, decoding and display.

The values represent individual snapshots of overall system CPU utilisation, averaged across eight logical processors.

They are not long-term averages or controlled benchmarks.

H.266 DVB-S2試験では、映像圧縮、変調、復調、映像復号、画面表示を同時に実行しています。

CPU使用率は8論理プロセッサの表示値を平均した撮影時点の観測値です。

長時間の平均値ではありません。

### 11.4 H.265 DVB-S2 self-test results

### H.265 DVB-S2自動試験結果

Reference environment:

- Debian 13 x86-64
- GNU Radio 3.10.12
- gr-dvbs2rx 130c315

| Symbol rate | Matching TS packets | Decoded frames |
|---|---:|---:|
| 333 kS/s | 7,196 | 224 |
| 125 kS/s | 2,055 | 170 |

### 11.5 Verification criteria / 判定条件

DVB-S2 self-tests verify the recovered transport stream.

- At least 65% of the original TS data is recovered.
- The entire recovered interval matches one contiguous interval of the original stream byte for byte.
- All recovered TS packets are aligned to 188-byte boundaries.
- Every packet begins with the synchronisation byte 0x47.
- At least 100 video frames are decoded.
- At least 50 distinct frame hashes are obtained.

初期同期および終了処理によるデータ欠落を考慮し、復元された区間全体を元のTSデータとバイト単位で照合します。

映像表示だけで自動試験の合格とは判定しません。

---

## 12. Limitations / 制限事項

This software loopback uses an ideal local IQ connection.

The following conditions are outside the scope of the current experiment.

- RF transmission
- RF noise
- Carrier frequency offset
- Sample clock error simulation
- Multipath propagation
- Recovery after simulated signal loss
- Audio transmission
- End-to-end latency measurement

The H.266 application uses an experimental timestamp arrangement for local playback.

Interoperability with external hardware receivers has not been established.

本ソフトウェアループバックは理想的なパソコン内部のIQ接続を使用しています。

以下の項目は現在の試験対象外です。

- 実際の電波送信
- 無線区間の雑音
- 搬送波周波数偏差
- サンプルクロック誤差のシミュレーション
- マルチパス
- 信号断からの復帰試験
- 音声伝送
- エンドツーエンドの遅延測定

H.266版ではローカル再生用の実験的なタイムスタンプ処理を使用しています。

外部ハードウェア受信機との相互接続性については未確認です。

---

<a id="troubleshooting"></a>
## 13. Troubleshooting / トラブルシューティング

### 13.1 vvencapp not found

### vvencappが見つからない場合

```bash
which vvencapp
```

```bash
find ~/src/vvenc -type f -name vvencapp -executable
```

Specify the executable manually.

実行ファイルを直接指定してください。

```bash
python3 h266_dvbs2.py \
    --encoder ~/src/vvenc/bin/release-static/vvencapp
```

### 13.2 Missing dvbs2-tx or dvbs2-rx

### DVB-S2送受信コマンドが見つからない場合

```bash
which dvbs2-tx

which dvbs2-rx
```

For a local installation:

ローカルインストールの場合は以下も確認してください。

```bash
ls -l .local/bin/dvbs2-tx

ls -l .local/bin/dvbs2-rx
```

If necessary, specify the directory containing `run.sh` and `.local`.

必要に応じて `run.sh` と `.local` があるフォルダーを指定してください。

```bash
python3 h266_dvbs2.py \
    --modem-dir ~/dvbs2-loopback \
    --self-test
```

### 13.3 Camera not available

### カメラが使用できない場合

```bash
ls -l /dev/video*
```

```bash
v4l2-ctl --list-devices
```

```bash
v4l2-ctl -d /dev/video0 --list-formats-ext
```

Test the camera directly.

カメラ単体の動作を確認してください。

```bash
ffplay -f v4l2 -i /dev/video0
```

Close other applications using the same camera.

同じカメラを使用している他のアプリケーションを終了してください。

### 13.4 No video immediately after startup

### 起動直後に映像が表示されない場合

H.266 encoding, buffering, DVB-S2 synchronisation and video decoding require time.

Allow several seconds to tens of seconds before concluding that reception has failed.

H.266のエンコード、バッファリング、DVB-S2同期、映像復号には時間が必要です。

数秒から数十秒程度待ってください。

### 13.5 PPS or NAL unit warnings

### PPSまたはNALユニットの警告

Examples:

```text
PPS id 0 not available
Failed to parse picture unit
Error parsing NAL unit
```

These messages may occur when reception starts in the middle of a video stream.

Wait for the next suitable random access picture and parameter sets.

If the warnings continue and no picture appears, test the H.266 video and MPEG-TS stages separately.

映像ストリームの途中から復号を開始した場合などに発生することがあります。

次のランダムアクセスポイントとパラメーターセットを待ってください。

警告が継続し受像できない場合は、H.266単独試験およびMPEG-TS単独試験を実施してください。

```bash
python3 h266_live.py --test
```

```bash
python3 h266_dvbs2.py --ts-only --self-test
```

### 13.6 CPU monitoring / CPU使用率の確認

```bash
sudo apt install -y htop
```

```bash
htop
```

### 13.7 Broken pipe

A broken pipe message may appear when stopping a running experiment.

If it occurs during startup or normal operation, check the preceding error messages.

プログラム終了時にBroken pipeが表示される場合があります。

起動時や通常動作中に発生する場合は、その直前のエラーを確認してください。

---

## 14. Project philosophy / 開発方針

The objective of this project is to make Digital Amateur Television more accessible.

A standard Linux computer can provide a practical starting point for experimenting with DVB-S2 and modern video compression technologies.

The initial software experiment requires no investment in specialised radio hardware.

The project also explores the potential of software-based H.266/VVC processing on general-purpose CPUs.

本プロジェクトの目的は、デジタルアマチュアテレビ（DATV）の普及と導入コストの低減です。

既に所有しているLinuxパソコンを活用することで、DVB-S2や最新の映像圧縮技術を体験できます。

最初のソフトウェアループバック試験では、専用無線機器を購入する必要がありません。

また、汎用CPUの高速化を活用したH.266/VVCソフトウェア処理の可能性を探求しています。

---

<a id="references"></a>
## 15. References and acknowledgements

## 参考資料と謝辞

### GNU Radio

https://www.gnuradio.org/

https://github.com/gnuradio/gnuradio

### gr-dvbs2rx

Igor Freire

https://github.com/igorauad/gr-dvbs2rx

### gr-dvbs2

Ron Economos

https://github.com/drmpeg/gr-dvbs2

### FFmpeg

https://ffmpeg.org/

### VVenC

Fraunhofer Heinrich Hertz Institute

https://github.com/fraunhoferhhi/vvenc

### VVenC build instructions

https://github.com/fraunhoferhhi/vvenc/wiki/Build

### VVdeC

https://github.com/fraunhoferhhi/vvdec

### British Amateur Television Club

https://batc.org.uk/

Special thanks to all developers and contributors involved in GNU Radio, gr-dvbs2rx, gr-dvbs2, FFmpeg and VVenC.

GNU Radio、gr-dvbs2rx、gr-dvbs2、FFmpeg、VVenCの開発者および関係者の皆様に感謝いたします。

---

## 16. Licence / ライセンス

GPL-3.0-or-later

See [LICENSE](./LICENSE).

Third-party software components retain their respective licences.

各外部ソフトウェアのライセンスは、それぞれの開発元の規定に従います。

---

## Author / 作者

**Shinji Yamazaki**

**JE1BTA**

Japan

https://github.com/shinji-y-jp

73 de JE1BTA
