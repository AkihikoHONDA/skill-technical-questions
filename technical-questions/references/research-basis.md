# 設計根拠と出典

作成日：2026-11-13。以下は資料をそのまま転載したものではなく、質問作成への適用関係を短く説明したもの。本スキル全体の有効性を直接検証した研究は提示していない。権威ある出典であることと、この運用手順の効果が実証されていることを混同しない。

## 1. 論証の構造：Toulmin

原典：Stephen E. Toulmin, *The Uses of Argument*, 1958／Updated edition, Cambridge University Press, 2003。
https://www.cambridge.org/core/books/uses-of-argument/26CF801BC12004587B66778297D5567C

本スキルでは「証拠があるか」だけでなく「その証拠から、なぜその結論に進めるか」を問うために用いる。主張、証拠、論拠、限定、例外などを区別する。

用語の公開解説：Purdue OWL, *Toulmin Argument*。
https://owl.purdue.edu/owl/general_writing/academic_writing/historical_perspectives_on_argumentation/toulmin_argument.html

原典の全文を今回検証したという意味ではない。用語整理は公開解説も確認した。論証分析の枠組みであり、短時間Q&Aの最適な質問順を証明するものではない。

## 2. 問い直す観点：Paul–Elder

Richard Paul and Linda Elder, *The Elements of Reasoning and the Intellectual Standards*, Foundation for Critical Thinking, April 1997。
https://www.criticalthinking.org/pages/the-elements-of-reasoning-and-the-intellectual-standards/480

目的、問い、仮定、視点、情報、概念、推論、含意を区別し、明確さ、正確さ、関連性、深さ、広さ、論理性を吟味する。本スキルでは、誤読・仮定の飛躍・周辺的な質問を減らし、研究の意義も問えるようにするために利用した。

批判的思考の規範的枠組みとして用いる。個別の質問が学会で有効であることを自動的に保証しない。

## 3. 実験研究の具体化：EURON GEM／IEEE RAS

F. Bonsignorio, J. Hallam, A. P. del Pobil, eds., *GEM guidelines: Euron GEM Sig report*, 2008。IEEE Robotics and Automation SocietyのR-Articles向け著者ガイドに掲載された要約を確認。
https://www.ieee-ras.org/publications/ram/information-for-authors/reproducible-articles-r-articles-short-replication-articles-r-articles-reply-articles/

仮定、評価基準、測定と方法の整合、再現に必要な情報、結果の公平な提示、結論の妥当性という観点を、ロボティクス等の実験発表への質問生成に使う。IEEE全体の普遍的な規格という意味ではない。構想検討や理論研究に、実験論文向けの項目を一律に要求しない。

## 4. 公開Q&Aの運用

Laurence Anthony, *Improving the Q&A Experience: A Collaborative Effort*, IEEE Professional Communication Society, 2015掲載。
https://procomm.ieee.org/improving-the-qa-experience-a-collaborative-effort/

一回の発言で一問、短く明確な表現、対象の提示、他の参加者の時間、発表者への敬意を重視する実務的指針として参照した。質問の効果量を示す介入試験として扱わない。

## 5. ユーザー指定と、本スキル独自の運用設計

「最後にレビューして順位を付け直す」「対象を狭くし、できるだけ短い回答から始められる質問にする」「質問前に具体的な良い点を添える」は、当初の利用者要望を反映したもの。1.2.0では追加の希望に合わせ、良い点を述べる前置きを候補群全体で一度に変更した。

イエス／ノー形式が常にオープン形式より優れているとする主張はしていない。数値・範囲・限定した説明の方が有益な場合はそちらを使う。また、具体的な肯定的前置きは希望する対話スタイルであり、付ければ心理的安全性が保証されるという因果的主張ではない。根拠がなければ称賛しない。

優先度の判定方法、出力カード、候補数の目安、二段階の自己レビューは本スキルの設計判断。実験的に検証された尺度ではない。過去の調査で提示したC-A-M-E-Sは独自の整理名だったため、本スキルでは既成の方法論として使わない。

## 6. Claude Codeの実装仕様

Anthropic, *Extend Claude with skills*。
https://code.claude.com/docs/en/skills

Anthropic, *Explore the .claude directory*。
https://code.claude.com/docs/en/claude-directory

Anthropic, *Skill authoring best practices*。
https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices

SKILL.md、YAMLメタデータ、補助ファイル、明示的な呼び出し、個人／プロジェクトの配置方法を公式資料で確認した。主ファイルを短くし、詳細な基準を補助ファイルへ分ける構成とした。仕様は変更され得るため、認識されない場合は実行環境のバージョンと公式資料を確認する。


## 7. 1.1.0で加えた運用上の区別

2026-11-13更新。発表目的別の順位、短い前置き、出力全体の推論監査、簡潔出力は、このスキルの改善案であり効果検証済みの尺度ではない。初版の利用結果を踏まえて設計したが、配布物のテスト資料はすべて架空で、実在の社内資料や出力は含めていない。

データ由来と検証の独立性を区別する際の参照：scikit-learn, Common pitfalls and recommended practices, Data leakage。
https://scikit-learn.org/stable/common_pitfalls.html

シミュレーションを用いた推定計算の確認にも別の検証目的があることの参照：Stan User's Guide, Simulation-Based Calibration Checking。
https://mc-stan.org/docs/stan-users-guide/simulation-based-calibration.html

これらは特定の発表の解析方法・実装・原因を特定する証拠ではない。提供資料を優先し、未知の条件を外部知識で補完しない。「SBCを必ず実施すべき」と一律に要求する趣旨でもない。

Claude Codeのスキル本体と補助資料の構成は、1.1.0作成時にも公式のskills資料で確認した。既存の理論文献すべてを改訂時に再調査したという意味ではない。

## 8. 1.2.0の運用改善

全体テーマへの貢献と聴衆への共有価値を主要な評価軸として明示した。共有価値は関心人数の推計や人気ではなく、「誰が何を理解・判断する際に回答を使えるか」で説明する。具体例から共通知見を引き出し、質問の対象まで抽象化しない。重要な安全・成立性の論点を、多数に受けそうにないという理由で下げない。

共通前置きを一度だけ使うこと、各問の分類・意図・回答から分かることを標準出力に残すことは、今回の利用者のフィードバックを反映した設計判断。心理的安全性や質問品質の改善を実証したという主張ではない。

Claude Codeのskills公式資料を本改訂でも確認した。スキル形式・補助ファイル構成は維持し、新しい指定はすべて自然言語の入力として扱う。既存文献をすべて再調査したわけではない。

## 9. 1.3.0：最終目標と証拠の接続

2026-11-13に以下の公式HTML資料を確認した。以下は既存資料の考え方であり、そのまま学会質問の順位付け方法を与えるものではない。質問の生成・採否・順位への適用は本スキルの設計判断。

NASA, *Systems Engineering Handbook*, “2.0 Fundamentals of Systems Engineering”, “4.1 Stakeholder Expectations Definition”。
https://www.nasa.gov/reference/2-0-fundamentals-of-systems-engineering/
https://www.nasa.gov/reference/4-1-stakeholder-expectations-definition/

NASAは、要求への適合を確認するverificationと、想定環境で意図した目的を満たすvalidationを区別する。また利用者・関係者の目標に対応する成功基準としてMeasures of Effectivenessを扱う。本スキルでは「個別性能が得られた」ことと「想定用途で価値が得られる」ことの接続を質問する際に参照する。NASAのレビューや規格をすべての発表に強制する趣旨ではない。

DARPA, *The Heilmeier Catechism*。
https://www.darpa.mil/about/heilmeier-catechism

研究計画を、達成目標、既存方法の限界、成功する理由、成功時の変化、リスク、中間・最終段階の成功判定などから検討するための問い。本スキルでは、目標の明確化と、途中の成果が最終目標に結び付くかを問う背景として参照する。原文の広い問いを口頭で列挙するのではなく、提供資料に即した単一の確認へ絞る。

「会の共有目的／最終目標／今回の成果」の三層を分けること、残課題と論証の飛躍を分けること、回答が次の判断へ与える影響で順位付けすることは、本スキルの運用上の統合。新しい学説名や、実証済みの評価式として扱わない。最終目標が未記載の基礎研究へ製品化を創作しない。

1.3.0ではスキルの呼出方式やインストーラを変更していない。従来の理論資料・実装資料をすべて再調査したという意味ではない。
