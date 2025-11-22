----------------------------------------------------------------------------
cmdLauncher Ver 0.0.1
                                          http://software.oreda.net/cmdlauncher/
                                          copyright (c)  by Takaaki Kurihara
----------------------------------------------------------------------------

■ 概要

    登録してあるソフトなどを検索して絞り、実行できるランチャーです。
    よく利用するソフト、フォルダー、サイト、ファイルなどを
    登録しておくことで、素早く起動させることができます。


■ 使い方

    1. config.iniを編集し、ソフトなどを登録します。
    2. cmdLauncher.exeを実行すると、登録したソフトの一覧が表示されます。
    3. 検索欄に文字を打ち込み、絞りこんでください。
       Enterで選択されているソフトが起動します。

       ダブルクリックでもソフトが起動します。
       選択して、右クリックから起動させたり、クリップボードにパスをコピーできます。

    ■利用する設定ファイルを変更する方法
    設定を記述するデフォルトは、config.iniですが、
    cmdLauncher.exeの引数にiniファイルを指定することで、
    利用するINIファイルを変更することができます。a:link:hover,a:link:hover,

    例えば、ショートカットを作成して、引数を追加したり、
    バッチファイルを作って起動させることができます。


■ 設定
    config.iniで設定できます。

    ※設定に間違えがあると起動しません。
      どうしても起動しない場合は最小設定にして起動するか確かめてみてください。

    config_sample.iniやconfig_sample_japanese.iniを参考にしてください。
    start_sample_ini.batやstart_sample_ini_japanese.batをダブルクリックすることで、
    各サンプル設定を利用することができます。

   ■Migemoで、ローマ字で日本語検索する方法
   Migemoを利用することで、ローマ字で日本語検索することができます。
   例えば、「hide」と入力することで、「秀丸XXXX」が候補にでます。
  
     1. config.iniで、「migemo = yes」

     2. KaoriYaで、C/Migemo for Windows 64bit をダウンロードします。
         http://www.kaoriya.net/software/cmigemo

     3. 解凍し、以下のファイルをDictフォルダーにコピー
         han2zen.dat
         hira2kata.dat
         migemo-dict
         roma2hira.dat
         zen2han.dat


■ キー操作
    Escape                初期化。起動直後の状態になり、入力欄にカーソルが移動します。
    Enter                 ソフトの起動
    上下カーソル          ソフトの選択
    Alt + F4              cmdLauncher終了
    Alt + F12             最前面に表示 (INIで変更可能)


■ インストール
    適当なフォルダに解凍後、cmdLauncher.exe をダブルクリックで実行してください。
    レジストリには一切変更を加えません。


■ アンインストール
    解凍したフォルダごと削除してください。レジストリは一切使用しておりません。


■ 動作確認環境
    Windows 7 (x64)


■ 使用しているサードパーティ製ライブラリ
    wxPython
    py2exe
    Python Win32 Extensions
    ConfigObject
    python-cmigemo


■使用許諾
    cmdLauncher はフリーウエアです。
    cmdLauncherのコードを解析・逆アセンブラすることを禁止いたします。
    また、このソフトを使用したことにより、なんらかの不利益が発生したとしても、保証することはできません。

    著作権はTakaaki Kuriharaにあります。

    本ソフトウェアの雑誌やWEBサイト等での紹介、リンクは無条件で許諾しています。
    事前、事後は問いませんのでご一報下さい。


■ 連絡先
    http://software.oreda.net/contact/
    バグやご意見ご感想があればお送りください。


■ 履歴
    Ver 0.0.1    2015/11/25

