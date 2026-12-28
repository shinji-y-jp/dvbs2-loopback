# gr-dvbs2rx と gr-dvbs2 のインストール | Installation guide

**JE1BTA · Ubuntu / Debian · GNU Radio 3.10 · Bash**

[DVB-S2 Loopback](https://github.com/shinji-y-jp/dvbs2-loopback) を使って、Linuxパソコンの中で映像を変調・復調し、元の映像に戻します。自動試験にはSDR、アンテナ、カメラは不要です。

Run the DVB-S2 video loopback entirely on a Linux computer. The self-test needs no SDR, antenna or camera.

| 目的 / Goal | 進む手順 / Steps |
|---|---|
| 初めてループバックを試す / First loopback | A |
| 送受信コマンドを手動で導入 / Install both modem commands manually | 1 → 2 → 4 |
| 両モジュールをソースから導入 / Build both modules | 1 → 2 → 3 → 4 |
| 既に両コマンドが動く / Both commands already work | 4 |

**gr-dvbs2rx は必須です。** Igor Freire 氏のプロジェクトが `dvbs2-rx` と `dvbs2-tx` の両方を提供します。送信コマンドは GNU Radio 標準の `gr-dtv` を使います。Ron Economos 氏の `gr-dvbs2` は別の送信モジュールです。このループバックの実行に手順3は不要です。

**gr-dvbs2rx is required.** It supplies both modem commands. The transmitter uses GNU Radio’s built-in gr-dtv blocks. The separate gr-dvbs2 transmitter in step 3 is optional for this application.

## A. 最初の試験 | Quick start

ループバックのZIPを展開し、`setup.sh` と `run.sh` があるフォルダーで端末を開きます。以下の例では `~/dvbs2-loopback` を使います。展開先が違う場合は読み替えてください。

Extract the project ZIP and open a terminal in the directory containing both scripts. Adjust the example path as needed.

```bash
cd ~/dvbs2-loopback &&
chmod +x setup.sh run.sh &&
./setup.sh &&
./run.sh --self-test --sr 333
```

`PASS` が出たら手順4へ進みます。セットアップは既存のコマンドを再利用するか、プロジェクト内にビルドします。依存パッケージの追加には管理者権限とネット接続が必要です。メモリが少ない場合は `JOBS=1 ./setup.sh` で再試行してください。

After PASS, continue to step 4. Setup reuses existing commands or builds locally. Installing prerequisites requires administrator access and an internet connection. Use one build job on low-memory machines.

## 1. 手動導入の準備 | Manual installation

以下はシステムの Python 3 とディストリビューション版 GNU Radio を使います。仮想環境を抜けてから実行してください。手動の `sudo make install` はシステム全体に反映されます。作業中にエラーが出たら、その段階で止めてください。

Use system Python 3 outside virtual environments. The manual installation is system-wide. Stop at the first failure. Run each block in Bash.

```bash
sudo apt update &&
sudo apt install -y git build-essential cmake pkg-config \
  gnuradio gnuradio-dev libboost-dev libsndfile1-dev libspdlog-dev \
  pybind11-dev python3-dev python3-numpy python3-packaging \
  python3-six python3-tk doxygen graphviz ffmpeg unzip
```

```bash
gnuradio-config-info --version
grep '^#define BOOST_LIB_VERSION' /usr/include/boost/version.hpp
/usr/bin/python3 -c 'import six, tkinter, gnuradio.dtv; print("Python OK")'
ffmpeg -hide_banner -encoders 2>/dev/null | grep libx265
ffplay -version | head -n 1
```

GNU Radio 3.10、`Python OK`、`libx265`、FFplay のバージョンを確認します。実機で発生した `No module named 'six'` はドキュメント生成時のエラーです。既存のビルドなら `sudo apt install python3-six` の後、手順2のビルドから再開できます。

Check for GNU Radio 3.10, Python OK, libx265 and FFplay. The python3-six package supplies the six module used during documentation generation.

## 2. gr-dvbs2rx（必須） | Required modem tools

### 2.1 ソース取得 | Get the source

新規の場合だけ実行します。既に `~/gr-dvbs2rx` がある場合は再取得せず、次の確認へ進みます。

Clone only once. If the directory already exists, check its contents first.

```bash
cd ~ &&
git clone --recursive https://github.com/igorauad/gr-dvbs2rx.git
```

```bash
cd ~/gr-dvbs2rx &&
git rev-parse --short HEAD &&
git ls-tree HEAD cpu_features
ls -l ~/gr-dvbs2rx/cpu_features/CMakeLists.txt
```

**最後のファイルがあれば2.3へ。** 見つからない場合は2.2へ進みます。ZIPから展開したソースには Git の管理情報がないため、Git の確認を省略し、ファイルの有無を確認します。

If the file exists, go to 2.3. For a source ZIP without Git metadata, skip the Git checks and verify the file directly.

### 2.2 cpu_features が空の場合 | Recover a missing submodule

Gitで取得した場合、まず親リポジトリが指定する版を再取得します。失敗しても既存のソースを削除する必要はありません。

For a Git checkout, retry the recorded submodule revision first.

```bash
cd ~/gr-dvbs2rx &&
git submodule sync -- cpu_features &&
git submodule update --init --recursive -- cpu_features &&
test -f cpu_features/CMakeLists.txt && echo "cpu_features OK"
```

**手動ダウンロード / Manual fallback**

JE1BTA のUbuntu実機では自動取得が完了せず、Googleから手動で取得しました。下記は再現用の手順です。実機で使用した正確な版は未記録です。

The Ubuntu run required a manual download from Google. The exact revision used on that machine was not recorded.

1. [gr-dvbs2rx](https://github.com/igorauad/gr-dvbs2rx) の `cpu_features @ …` を開きます。Git版では上の `git ls-tree` に表示されたコミットを優先します。確認時の参照先は [Google cpu_features 69d3993](https://github.com/google/cpu_features/tree/69d39934e83be9a0133d2850f15f5debd5eba06f) です。  
   Follow the submodule link for your checkout. The linked revision is an example.
2. Google側で **Code → Download ZIP** を選び、展開します。上記の版は[こちらからZIPを直接取得](https://github.com/google/cpu_features/archive/69d39934e83be9a0133d2850f15f5debd5eba06f.zip)できます。  
   Download and extract the ZIP for the selected revision.
3. 空の `~/gr-dvbs2rx/cpu_features/` に、展開したフォルダーの**中身**をコピーします。既存ファイルがある場合は上書きせず、先に内容を確認してください。  
   Copy the contents into the empty directory. Avoid nesting the extracted folder inside it.

```bash
ls -l ~/gr-dvbs2rx/cpu_features/CMakeLists.txt
```

### 2.3 ビルドとテスト | Build and test

```bash
cd ~/gr-dvbs2rx &&
test -f cpu_features/CMakeLists.txt &&
cmake -S . -B build -DPYTHON_EXECUTABLE=/usr/bin/python3 &&
cmake --build build -j2 &&
(cd build && ctest --output-on-failure)
```

テスト結果を確認してからインストールします。失敗時はインストールせず、最初のエラーを確認します。メモリが少ない場合は `-j2` を `-j1` に変更します。

Review the test results before installing. If a test fails, inspect the first error. Use one job if memory is limited.

```bash
cd ~/gr-dvbs2rx/build &&
sudo make install &&
sudo ldconfig &&
command -v dvbs2-tx &&
command -v dvbs2-rx &&
dvbs2-tx --help &&
dvbs2-rx --help
```

両方のヘルプが表示されたら、ループバックだけを試す方は手順4へ進みます。

Once both help screens work, go to step 4 for the loopback.

## 3. gr-dvbs2（任意） | Optional transmitter

### 3.1 Pcap とソース | Pcap and source

`Pcap required to compile dvbs2` が表示された場合も、この開発パッケージを追加します。

Install the Pcap development files before configuring the transmitter.

```bash
sudo apt install -y libpcap-dev
```

新規の場合のみ / Fresh checkout only

```bash
cd ~ &&
git clone https://github.com/drmpeg/gr-dvbs2.git
```

```bash
cd ~/gr-dvbs2 &&
cmake -S . -B build -DPYTHON_EXECUTABLE=/usr/bin/python3 &&
cmake --build build -j2
```

成功すれば3.3へ。Boost.Asio の旧APIに関するエラーが出た場合だけ3.2へ進みます。

If the build succeeds, skip to 3.3. Apply 3.2 only for the old Asio API errors.

### 3.2 Boost 1.90 互換修正 | Boost.Asio compatibility

Ubuntu実機では `BOOST_LIB_VERSION "1_90"` で `udp::resolver::query` が使えませんでした。ヘッダーの型を `io_context` に変更し、ホスト名、ポート、`passive` を直接渡します。変数名 `d_io_service` は維持します。

The following local patch preserves the passive flag and uses the first resolved endpoint. It checks the original text, creates backups and stops if the source differs or a backup exists. Skip it if upstream has already fixed the code.

以下は旧コードの一致を確認し、元ファイルを同じ場所に `.bak` 付きで保存します。既存バックアップがある場合やコードが違う場合は書き換えません。行番号には依存しません。

```bash
cd ~/gr-dvbs2/lib && python3 - <<'PY'
from pathlib import Path
import re
import shutil

h = Path("bbheader_source_impl.h")
cc = Path("bbheader_source_impl.cc")
header, source = h.read_text(), cc.read_text()
new_h, nh = re.subn(
    r"boost::asio::io_service(?=\s+d_io_service\s*;)",
    "boost::asio::io_context", header)
old = (r"boost::asio::ip::udp::resolver::query\s+query\(host,\s*s_port,\s*"
       r"boost::asio::ip::resolver_query_base::passive\);\s*"
       r"d_endpoint\s*=\s*\*resolver\.resolve\(query\);")
new = ("auto results = resolver.resolve(host, s_port, "
       "boost::asio::ip::resolver_base::passive);\n"
       "        d_endpoint = results.begin()->endpoint();")
new_cc, nc = re.subn(old, lambda m: new, source)
if (nh, nc) != (1, 1):
    raise SystemExit("Source differs or already patched. No changes.")
for p in (h, cc):
    if Path(str(p) + ".bak").exists():
        raise SystemExit("Backup exists. No changes.")
for p in (h, cc):
    shutil.copy2(p, str(p) + ".bak")
h.write_text(new_h)
cc.write_text(new_cc)
print("Patched both files. Backups saved.")
PY
```

修正内容を確認して再ビルド / Review and rebuild

```bash
cd ~/gr-dvbs2 &&
git diff -- lib/bbheader_source_impl.h lib/bbheader_source_impl.cc &&
cmake --build build -j2
```

<details>
<summary>修正を取り消す場合のみ | Restore the two backups only if needed</summary>

復元すると修正後の編集も失われます。This replaces both edited files with their backups.

```bash
cd ~/gr-dvbs2/lib &&
test -f bbheader_source_impl.h.bak &&
test -f bbheader_source_impl.cc.bak &&
cp -i bbheader_source_impl.h.bak bbheader_source_impl.h &&
cp -i bbheader_source_impl.cc.bak bbheader_source_impl.cc
```

</details>

### 3.3 インストール | Install

ビルド成功後に実行します。GNU Radio Companion を開いている場合は再起動してください。

Install after a successful build and restart GNU Radio Companion.

```bash
cd ~/gr-dvbs2/build &&
sudo make install &&
sudo ldconfig &&
ldconfig -p | grep libgnuradio-dvbs2
```

一覧で `libgnuradio-dvbs2.so` を確認します。`libgnuradio-dvbs2rx.so` は受信側です。ライブラリの登録確認に加え、GRCで目的の送信ブロックが利用できるか確認します。

Look for libgnuradio-dvbs2.so and check the transmitter blocks in GRC. The loopback self-test alone does not validate this optional module.

## 4. 動作確認 | Verify the loopback

プロジェクトのフォルダーで実行します。Run in the loopback application directory.

```bash
cd ~/dvbs2-loopback &&
chmod +x run.sh &&
./run.sh --self-test --sr 333
```

`PASS` は同期後に復元したTSの照合と映像復号が合格したことを示します。次に低シンボルレートを試せます。

PASS confirms the recovered TS comparison and video decoding. Then try the lower symbol rate.

```bash
./run.sh --self-test --sr 125
```

GUIを起動し、まず「テスト映像」、停止後に「カメラ」を選びます。カメラは既定で `/dev/video0` を使います。表示まで数秒から数十秒かかることがあります。

Start the GUI, choose Test pattern, then Stop and Camera. Allow time for synchronization and decoding.

```bash
./run.sh
```

| 試験条件 / Mode | 333 kS/s | 125 kS/s |
|---|---|---|
| 映像 / Video | H.265, 640×360, 10 fps | H.265, 320×180, 10 fps |
| 変調 / Modulation | QPSK 3/4 | QPSK 3/4 |
| Pilot / Roll-off | ON / 0.20 | ON / 0.20 |

**実機記録 / Field note — JE1BTA, 2026-12-29**

UbuntuノートPCで、333 kS/s、QPSK 3/4、Pilot ON、H.265、RF OFF のGUIと実カメラの受像を確認しました。手動で依存関係を補った環境です。自動セットアップ単独での成功、両レートの自動試験結果、任意の送信モジュール単体の動作は、この受像記録からは判定できません。

The Ubuntu laptop displayed live camera video at 333 kS/s with RF off after manual dependency work. This observation covers GUI reception. It does not establish a clean unattended installation, self-test results for both rates or operation of the optional transmitter.

## 参考資料 | References

- [JE1BTA – DVB-S2 Loopback](https://github.com/shinji-y-jp/dvbs2-loopback)
- [Igor Freire – gr-dvbs2rx](https://github.com/igorauad/gr-dvbs2rx) · [Build instructions](https://github.com/igorauad/gr-dvbs2rx/blob/master/docs/installation.md)
- [Ron Economos – gr-dvbs2](https://github.com/drmpeg/gr-dvbs2)
- [Google – cpu_features](https://github.com/google/cpu_features)
- [Boost.Asio – Revision history](https://www.boost.org/doc/libs/latest/doc/html/boost_asio/history.html) · [Resolver flags](https://www.boost.org/doc/libs/latest/doc/html/boost_asio/reference/ip__resolver_base.html)
