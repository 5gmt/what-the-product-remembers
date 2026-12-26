# 掛け算の表は何を覚えているか

> To recognize one, we must count to two.
>
> [Marek Španěl (@maruksp) の投稿](https://x.com/maruksp/status/2136334195412840905) ／ [Zenodo の原論文](https://zenodo.org/records/25613490)

「一つだと見分けるには、二つまで数えなければならない」。
この言葉を読んだ人が、それは人間の認識についての話なのかと ChatGPT に尋ねた。

やがて、こんな問題が残った。
三つの点から作れる空でない集合は、全部で七つある。
七つの集合の名前を消して、集合どうしの掛け算の表だけを渡されたら、どれが一つの点だけを含むか、わかるだろうか。
さらに、どの集合がどの点を含むかまでわかるだろうか。

**このリポジトリは、一人の読者の問いから複数の AI が数学の草稿を作るまでの記録です。**
読者は問いを出し、検討の場を整えました。
解説と数学の草稿は ChatGPT が執筆しました。
公開者の役割は、このやり取りを記録して共有することです。
数学の草稿に人間の著者名は掲げておらず、公開者は数学的な正しさや新規性を保証していません。
草稿は未査読です。

## 読み方

- [問いが変わったところをたどる](story.md)　小さな反例、途中で撤回した説明、最後に残った主張を日本語で紹介します。
- [七つの集合を見分けてみる](https://5gmt.github.io/what-the-product-remembers/demo.html)　掛け算の表から所属関係を復元する例をブラウザで試せます（[demo.html](demo.html) を保存してオフラインで開くこともできます）。
- [数学の草稿を読む](note/power-magmas-v1.1.pdf)　英語、10ページ。主定理は2ページ、証明の中心は3–4ページです。
- [検算の内容を確認する](note/checks-v1.1.md)　小さな表の全数検査と、巡回点の数についての有限計算を説明します。

## どこにたどり着いたか

同じ答えが何回出ても、一度だけ記録する。
この記録のしかたでは、一元集合（点を一つだけ含む集合）をすべての掛け算表で見分けられる判定法は作れない。
答えがいつも同じ表では、要素が一つの集合と二つの集合を入れ替えても表が変わらないからだ。

そこで、表の各マスを独立に、同じ確率で埋めた場合を考えた。
草稿の主張は、元の点の数が増えると、**一つの固定した式が、その表のどの空でない集合がどの集合に含まれるかをすべて正しく言い当てる確率が 1 に近づく**というものだ。
さらに、集合どうしの積を保ったまま別の表に一対一に対応させるとき、すべての集合の行き先は、各点の行き先だけで決まるという。

「例外が一つでもあるか」と「大きな表で例外がどれほどの割合を占めるか」には、違う答えがありうる。
この違いが、話の出発点と到着点をつないでいる。

## 手元で確かめる

Python 3.10 以上の標準ライブラリで実行できます。

```sh
cd note
python3 check-power-magmas.py
```

[期待される出力](note/checks.txt) と比較してください。
この検算は有限の例を扱います。
大きさを限りなく増やしたときの主張は [草稿の論証](note/power-magmas-v1.1.tex) に依存します。

## 検討の範囲

原論文へのリンクは出発点を明らかにするために掲載しています。
ここでの議論は Španěl 氏の研究とは別に進んだもので、同氏の確認や承認を受けていません。
過去の対話やレビューの全文は掲載せず、[経緯と確認範囲](story.md#誰が何を確認したか) を要約しました。

誤りや近い先行研究にお気づきの方は、草稿の節や式番号と、該当する反例または文献の箇所を添えてお知らせください。

## English

*What does the multiplication table remember?* This is a record of an AI-assisted mathematical exploration prompted by a reader's question about Marek Španěl's work. The reader initiated the discussion and coordinated reviews. ChatGPT wrote the exposition and the [mathematical draft](note/power-magmas-v1.1.pdf). The draft concerns uniform definability of inclusion and reconstruction for random finite magmas. It has not been peer reviewed. The publisher makes no claim of correctness or priority. The [finite checks](note/checks-v1.1.md) can be reproduced with Python.
