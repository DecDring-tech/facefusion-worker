// Product 18: Roofing Workmanship Guarantee Certificate (Word). node build_guarantee.js -> .docx (then convert to PDF with soffice)
const fs = require("fs");
const path = require("path");
const { Document, Packer, Paragraph, TextRun, Table, TableRow, TableCell, WidthType, AlignmentType, BorderStyle,
        ShadingType, LevelFormat, PageBreak } = require("docx");

const F = "Arial";
const W = 9638; // A4 width minus 2 x 0.75in margins (11906 - 2*1134)
const line = { style: BorderStyle.SINGLE, size: 6, color: "999999" };
const borders = { top: line, bottom: line, left: line, right: line };

const p = (text, o = {}) => new Paragraph({ spacing: { after: o.after ?? 80 }, alignment: o.align,
  children: [new TextRun({ text, font: F, size: o.size ?? 21, bold: o.bold, italics: o.italics, color: o.color })] });
const bullet = (text) => new Paragraph({ numbering: { reference: "b", level: 0 }, spacing: { after: 40 },
  children: [new TextRun({ text, font: F, size: 20 })] });
const h = (text) => new Paragraph({ heading: "Heading2", spacing: { before: 160, after: 80 }, keepNext: true,
  children: [new TextRun({ text, font: F, size: 24, bold: true, color: "1F3864" })] });

function fieldTable(rows) {
  const c1 = 3000, c2 = W - c1;
  return new Table({ width: { size: W, type: WidthType.DXA }, columnWidths: [c1, c2],
    rows: rows.map(([label, hint, tall]) => new TableRow({ height: { value: tall ? 1200 : 620, rule: "atLeast" }, children: [
      new TableCell({ width: { size: c1, type: WidthType.DXA }, borders, shading: { fill: "EEF2F8", type: ShadingType.CLEAR },
        margins: { top: 60, bottom: 60, left: 100, right: 100 }, children: [p(label, { bold: true, size: 20, after: 0 })] }),
      new TableCell({ width: { size: c2, type: WidthType.DXA }, borders, margins: { top: 60, bottom: 60, left: 100, right: 100 },
        children: [p(hint || "", { size: 18, color: "8A8A8A", italics: true, after: 0 })] }),
    ] })) });
}

const page1 = [
  p("[YOUR BUSINESS NAME]", { size: 28, bold: true, align: AlignmentType.CENTER, after: 0 }),
  p("[Address] · [Phone] · [Email]", { size: 19, align: AlignmentType.CENTER, color: "555555", after: 200 }),
  p("WORKMANSHIP GUARANTEE", { size: 40, bold: true, align: AlignmentType.CENTER, color: "1F3864", after: 60 }),
  p("Certificate no. ________", { size: 20, align: AlignmentType.CENTER, after: 220 }),
  fieldTable([
    ["Customer name", ""],
    ["Property address (where the work was done)", "", true],
    ["Work carried out", "e.g. Re-roof of rear slope in concrete interlocking tiles, new membrane and battens, dry ridge", true],
    ["Date work completed", ""],
    ["Guarantee period", "e.g. 10 years from the date work completed"],
    ["Guarantee ends on", ""],
    ["Invoice / job ref", ""],
  ]),
  p("", { after: 120 }),
  p("We guarantee the workmanship of the work described above for the guarantee period. If a fault appears that is caused by "
    + "our workmanship, we will come back and put it right free of charge. The terms on the next page explain what is covered, "
    + "what is not, and how to make a claim.", { size: 20, after: 120 }),
  p("This guarantee is in addition to your legal rights. It does not affect your statutory rights as a consumer. For example, under the "
    + "Consumer Rights Act 2015 work must be carried out with reasonable care and skill. For information about your rights, "
    + "contact Citizens Advice.", { size: 20, bold: true, after: 200 }),
  fieldTable([["Signed for the business", ""], ["Name and position", ""], ["Date", ""]]),
  p("", { after: 120 }),
  p("Keep this certificate with your house documents. It transfers to a new owner if you sell the property "
    + "(delete this line if you do not offer that).", { size: 17, italics: true, color: "555555", after: 0 }),
];

const page2 = [
  new Paragraph({ children: [new PageBreak()] }),
  p("Guarantee terms", { size: 32, bold: true, color: "1F3864", after: 120 }),
  p("[EDIT THESE TERMS TO MATCH WHAT YOU REALLY OFFER, THEN DELETE THIS LINE. Keep them fair and in plain English.]",
    { size: 18, italics: true, color: "C00000", after: 100 }),
  h("1. Who gives this guarantee"),
  p("[Your business name and address], the business named on the front of this certificate (\"we\", \"us\")."),
  h("2. What is covered"),
  bullet("Faults in the work listed on the front that are caused by our workmanship, e.g. slipped tiles we fixed, failed flashings we fitted, leaks at joints we made."),
  bullet("We will inspect, and if the fault is our workmanship we will repair it at no cost to you (labour and materials)."),
  h("3. What is not covered"),
  bullet("Parts of the roof or building that we did not work on."),
  bullet("Damage from storms or winds beyond normal UK weather, fallen trees, fire, impact or vandalism. Your home insurance may cover these."),
  bullet("Faults caused by work done by anyone else after us, or by changes such as satellite dishes, solar panels or aerials fitted later."),
  bullet("Lack of normal maintenance, e.g. gutters and valleys not cleared, moss left to build up."),
  bullet("Materials that fail for reasons other than how we fitted them. These are covered by the manufacturer's own warranty where one exists, and we will help you claim."),
  bullet("Condensation, or damp from causes other than our work (e.g. rising damp, plumbing leaks)."),
  h("4. How to make a claim"),
  bullet("Contact us as soon as you notice a problem, by phone or email (details on the front), quoting the certificate number."),
  bullet("Please send photos if you can safely take them. Do not go on the roof yourself."),
  bullet("We will arrange to inspect within [X] working days and tell you in writing whether the fault is covered."),
  bullet("If you need emergency work to stop further damage before we can attend, keep receipts and photos and tell us as soon as possible."),
  h("5. If we cannot put it right"),
  p("If we cease trading, this guarantee ends, because it is given by us. [If you have bought an insurance-backed guarantee "
    + "for this work, its details are: ________. Otherwise delete this sentence.] Your statutory rights against us are not affected."),
  h("6. Transfer"),
  p("[Choose one and delete the other:] This guarantee transfers to the next owner of the property for the rest of the period. / "
    + "This guarantee is for the customer named on the front only."),
  p("", { after: 60 }),
  p("This template was made with the help of AI. It is not legal advice. Read it carefully and change it to fit your business "
    + "before you use it.", { size: 16, italics: true, color: "777777" }),
];

const doc = new Document({
  styles: { default: { document: { run: { font: F, size: 21 } } },
    paragraphStyles: [{ id: "Heading2", name: "Heading 2", basedOn: "Normal", next: "Normal", quickFormat: true,
      run: { font: F, size: 24, bold: true }, paragraph: { spacing: { before: 160, after: 80 }, keepNext: true } }] },
  numbering: { config: [{ reference: "b", levels: [{ level: 0, format: LevelFormat.BULLET, text: "•", alignment: AlignmentType.LEFT,
    style: { paragraph: { indent: { left: 400, hanging: 260 } } } }] }] },
  sections: [{ properties: { page: { size: { width: 11906, height: 16838 }, margin: { top: 1000, bottom: 900, left: 1134, right: 1134 } } },
    children: [...page1, ...page2] }],
});
const out = path.join(__dirname, "Roofing-Workmanship-Guarantee-Certificate.docx");
Packer.toBuffer(doc).then((b) => { fs.writeFileSync(out, b); console.log("saved", out); });
