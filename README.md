# Jordan — tax and benefit guide

**Site: <https://public-policy-guides.github.io/jordan/>** · part of [Public Policy Guides](https://public-policy-guides.github.io/)

An open, sourced guide to the tax and social benefit legislation of Jordan: what the law says, how it has changed, and where each rule comes from, with references to the official texts.

- **Status**: draft.
- **Read**: [English](https://public-policy-guides.github.io/jordan/en/).
- **Feedback**: corrections and comments are welcome as [issues](https://github.com/public-policy-guides/jordan/issues).

## العربية

<div dir="rtl">

دليل مفتوح وموثَّق للتشريع الجبائي والاجتماعي في الأردن: ما ينصّ عليه القانون، وكيف تطوّر، ومن أين تأتي كلّ قاعدة، مع الإحالة إلى النصوص الرسمية. الحالة: مسودة. الموقع: <https://public-policy-guides.github.io/jordan/>. نرحّب بالتصويبات والملاحظات عبر الـ *issues*.

</div>

## For maintainers (notes in French)

Site Quarto multi-volumes, en anglais, sur la fiscalité et la protection sociale jordaniennes :
histoire des dispositifs, textes qui les régissent (rattachés au Journal officiel, *al-Jarida
al-Rasmiya*), barèmes et séries. Bâti sur le cœur `socle-socio-fiscal`, sur le modèle des repères
du Sénégal, de la Côte d'Ivoire, du Mali et de la Tunisie.

- Plan : `structure-en.yml` (séquence des comptes nationaux, gabarit du socle).
- Sources : `../sources-mena` (registre, corpus, index).
- Rendu : `uv run socle-assembler --manifeste structure-en.yml --racine site`.
