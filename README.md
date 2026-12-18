# Public Policy Guide — Jordan

**Site: <https://public-policy-guides.github.io/jordan/>** · part of [Public Policy Guides](https://public-policy-guides.github.io/)

An open, sourced guide to the tax and social benefit legislation of Jordan: what the law says, how it has changed, and where each rule comes from, with references to the official texts.

- **Status**: draft.
- **Read**: [English](https://public-policy-guides.github.io/jordan/en/).
- **Feedback**: corrections and comments are welcome as [issues](https://github.com/public-policy-guides/jordan/issues).

## العربية

<div dir="rtl">

دليل مفتوح وموثَّق للتشريع الجبائي والاجتماعي في الأردن: ما ينصّ عليه القانون، وكيف تطوّر، ومن أين تأتي كلّ قاعدة، مع الإحالة إلى النصوص الرسمية. الحالة: مسودة. الموقع: <https://public-policy-guides.github.io/jordan/>. نرحّب بالتصويبات والملاحظات عبر *Issues* على GitHub.

</div>

## License

- **Code** (scripts, simulators, models): [GNU AGPL v3 or later](LICENSE). If you run a modified version as a service, you must offer its source code to its users.
- **Content** (texts, tables, series compiled for the guide): [Creative Commons Attribution-ShareAlike 4.0](LICENSE-content.txt) (CC BY-SA 4.0).
- Official texts quoted or reproduced remain subject to their own terms. To cite the guide, see [CITATION.cff](CITATION.cff).

Licence : code sous AGPL v3 ou ultérieure, contenu sous CC BY-SA 4.0.

<div dir="rtl">

الرخصة: الشيفرة البرمجية بموجب رخصة AGPL الإصدار 3 أو أي إصدار لاحق، والمحتوى بموجب رخصة CC BY-SA 4.0.

</div>

## For maintainers (notes in French)

Site Quarto multi-volumes, en anglais, sur la fiscalité et la protection sociale jordaniennes :
histoire des dispositifs, textes qui les régissent (rattachés au Journal officiel, *al-Jarida
al-Rasmiya*), barèmes et séries. Bâti sur le cœur `socle-socio-fiscal`, sur le modèle des repères
du Sénégal, de la Côte d'Ivoire, du Mali et de la Tunisie.

- Plan : `structure-en.yml` (séquence des comptes nationaux, gabarit du socle).
- Sources : `${POLICY_GUIDES_SOURCES}/mena` (registre, corpus, index).
- Rendu : `uv run ppg-assemble --manifest structure-en.yml --root site`.
