// Product 40: UK CV template pack (3 designs x CV + cover letter + references, plus a quick guide). Editable Word (.docx), A4.
// Chosen from sales evidence (business/DEMAND_EVIDENCE.md #2, 19/12/2026). Run: node build_cv.js  -> out/*.docx
// The example person is made up. Phone 07700 900xxx is Ofcom's range reserved for drama; example.com is reserved for examples.
const fs = require("fs");
const path = require("path");
const {
  Document, Packer, Paragraph, TextRun, AlignmentType, BorderStyle, Table, TableRow, TableCell, WidthType,
  ShadingType, TabStopType, LevelFormat, VerticalAlign, TableLayoutType, HeadingLevel, Footer, PageNumber,
} = require("docx");

const OUT = path.join(__dirname, "out");
fs.mkdirSync(OUT, { recursive: true });
const A4 = { width: 11906, height: 16838 };
const M = 794; // 0.55 in margins (CVs are tight; body text stays 10.5 pt)
const FULLW = A4.width - 2 * M;

const P = {
  name: "Sam Taylor",
  title: "Operations Coordinator",
  town: "Manchester",
  phone: "07700 900123",
  email: "sam.taylor@example.com",
  link: "linkedin.com/in/your-name",
  profile:
    "Organised and reliable operations coordinator with six years' experience keeping busy teams on schedule. " +
    "I plan rotas for 40+ staff, handle supplier orders and customer queries, and I'm known for clear communication " +
    "and calm problem-solving. Looking for a role where I can take on more responsibility for planning and reporting.",
  skills: ["Scheduling and rotas", "Stock and supplier orders", "Customer service", "Microsoft 365 and Google Workspace",
    "Reporting and spreadsheets", "Training new starters"],
  jobs: [
    { role: "Operations Coordinator", org: "Northway Logistics Ltd, Manchester", dates: "Mar 2022 – Present",
      points: ["Plan weekly rotas for 42 warehouse and driver staff, cutting last-minute agency cover by a third.",
        "Place and track supplier orders worth about £30,000 a month; first point of contact for delivery issues.",
        "Built a simple spreadsheet tracker for missed deliveries that the site manager now uses in weekly meetings."] },
    { role: "Customer Service Team Leader", org: "Brightside Home Supplies, Stockport", dates: "Jun 2019 – Feb 2022",
      points: ["Led a team of 6 handling phone, email and in-store queries.",
        "Trained 15 new starters and wrote the team's how-to guide for returns and refunds.",
        "Kept complaint replies within 48 hours during the 2020–21 online order peak."] },
    { role: "Sales Assistant", org: "Brightside Home Supplies, Stockport", dates: "Sep 2017 – May 2019",
      points: ["Served customers, handled cash and card payments, and helped with stock counts and deliveries."] },
  ],
  edu: [
    { what: "Level 3 Diploma in Business Administration", where: "Northfield College", dates: "2019 – 2020" },
    { what: "A levels: English Language (B), Business (B), Psychology (C)", where: "Riverside Sixth Form College", dates: "2015 – 2017" },
    { what: "GCSEs: 9 at grades A*–C, including English and Maths", where: "Westbrook High School", dates: "2010 – 2015" },
  ],
  extra: ["Full UK driving licence", "First Aid at Work certificate (2025)", "Conversational Spanish"],
  interests: "Five-a-side football, volunteering at a local food bank, and cooking for friends.",
};
const REFS = [
  ["Jordan Ellis", "Site Manager, Northway Logistics Ltd", "Address line, Town, Postcode", "07700 900456", "j.ellis@example.com", "Current line manager"],
  ["Priya Shah", "Store Manager, Brightside Home Supplies", "Address line, Town, Postcode", "07700 900789", "p.shah@example.com", "Former line manager"],
];

const DESIGNS = {
  Classic: { font: "Arial", head: "1F3864", accent: "1F3864", nameSize: 40, center: true, rule: true, sidebar: false, upper: true },
  Modern: { font: "Calibri", head: "0E6655", accent: "0E6655", nameSize: 44, center: false, rule: false, sidebar: true, upper: true, side: "E8F3F1" },
  Minimal: { font: "Georgia", head: "222222", accent: "8A6D3B", nameSize: 38, center: false, rule: true, sidebar: false, upper: false },
};

const SZ = 21; // 10.5 pt body
function run(text, d, o = {}) { return new TextRun({ text, font: d.font, size: o.size || SZ, bold: o.bold, italics: o.italics, color: o.color }); }
function para(children, o = {}) { return new Paragraph({ children, spacing: { before: o.before || 0, after: o.after === undefined ? 60 : o.after, line: o.line || 264 }, alignment: o.align, tabStops: o.tabs, keepNext: o.keepNext, numbering: o.numbering, border: o.border, indent: o.indent }); }
function heading(t, d, w) {
  return new Paragraph({ heading: HeadingLevel.HEADING_2, children: [run(d.upper ? t.toUpperCase() : t, d, { bold: true, size: d.upper ? 22 : 25, color: d.head })],
    spacing: { before: 200, after: 80, line: 264 }, keepNext: true,
    border: d.rule ? { bottom: { style: BorderStyle.SINGLE, size: 6, color: d.accent, space: 2 } } : undefined,
  });
}
function bullet(t, d) { return para([run(t, d)], { numbering: { reference: "dots", level: 0 }, after: 40 }); }
function rightTab(w) { return [{ type: TabStopType.RIGHT, position: w }]; }
function jobBlock(j, d, w) {
  const out = [para([run(j.role, d, { bold: true }), run("\t" + j.dates, d, { color: "555555" })], { tabs: rightTab(w), keepNext: true, after: 0, before: 80 }),
    para([run(j.org, d, { italics: true, color: "444444" })], { keepNext: true, after: 60 })];
  j.points.forEach((p) => out.push(bullet(p, d)));
  return out;
}
function eduBlock(e, d, w) {
  return [para([run(e.what, d, { bold: true }), run("\t" + e.dates, d, { color: "555555" })], { tabs: rightTab(w), keepNext: true, after: 0, before: 60 }),
    para([run(e.where, d, { italics: true, color: "444444" })], { after: 60 })];
}
function nameBlock(d, w) {
  const al = d.center ? AlignmentType.CENTER : AlignmentType.LEFT;
  return [
    para([run(P.name, d, { bold: true, size: d.nameSize, color: d.head })], { align: al, after: 20 }),
    para([run(P.title, d, { size: 24, color: d.accent })], { align: al, after: 60 }),
    para([run(`${P.town}  |  ${P.phone}  |  ${P.email}  |  ${P.link}`, d, { size: 19, color: "444444" })], {
      align: al, after: 120, border: d.rule ? undefined : { bottom: { style: BorderStyle.SINGLE, size: 8, color: d.accent, space: 6 } },
    }),
  ];
}
function skillsTable(d, w) {
  const half = Math.floor(w / 2);
  const col = (items) => new TableCell({ width: { size: half, type: WidthType.DXA }, borders: noBorders(), children: items.map((s) => bullet(s, d)) });
  const n = Math.ceil(P.skills.length / 2);
  return new Table({ width: { size: half * 2, type: WidthType.DXA }, columnWidths: [half, half], borders: noBorders(),
    rows: [new TableRow({ children: [col(P.skills.slice(0, n)), col(P.skills.slice(n))] })] });
}
function noBorders() { const n = { style: BorderStyle.NONE, size: 0, color: "FFFFFF" }; return { top: n, bottom: n, left: n, right: n, insideHorizontal: n, insideVertical: n }; }

function cvSingle(d) {
  const w = FULLW;
  const c = [...nameBlock(d, w)];
  c.push(heading("Personal profile", d, w), para([run(P.profile, d)]));
  c.push(heading("Key skills", d, w), para([run(P.skills.join("  ·  "), d)]));
  c.push(heading("Employment history", d, w));
  P.jobs.forEach((j) => c.push(...jobBlock(j, d, w)));
  c.push(heading("Education and qualifications", d, w));
  P.edu.forEach((e) => c.push(...eduBlock(e, d, w)));
  c.push(heading("Additional information", d, w));
  P.extra.forEach((x) => c.push(bullet(x, d)));
  c.push(heading("Interests", d, w), para([run(P.interests, d)]));
  c.push(heading("References", d, w), para([run("Available on request.", d)]));
  return c;
}
function cvSidebar(d) {
  const sw = 3300, mw = FULLW - sw;
  const pad = { top: 200, bottom: 200, left: 220, right: 220 };
  const side = [];
  side.push(para([run(P.name, d, { bold: true, size: 36, color: d.head })], { after: 20 }));
  side.push(para([run(P.title, d, { size: 22, color: d.accent })], { after: 160 }));
  const sh = (t) => para([run(t.toUpperCase(), d, { bold: true, size: 20, color: d.head })], { before: 200, after: 60, keepNext: true });
  side.push(sh("Contact"));
  [P.town, P.phone, P.email, P.link].forEach((x) => side.push(para([run(x, d, { size: 19 })], { after: 40 })));
  side.push(sh("Key skills"));
  P.skills.forEach((x) => side.push(para([run(x, d, { size: 19 })], { after: 50 })));
  side.push(sh("Also"));
  P.extra.forEach((x) => side.push(para([run(x, d, { size: 19 })], { after: 50 })));
  side.push(sh("Interests"));
  side.push(para([run(P.interests, d, { size: 19 })]));
  const iw = mw - 440;
  const main = [];
  main.push(heading("Profile", d, iw), para([run(P.profile, d)]));
  main.push(heading("Employment history", d, iw));
  P.jobs.forEach((j) => main.push(...jobBlock(j, d, iw)));
  main.push(heading("Education and qualifications", d, iw));
  P.edu.forEach((e) => main.push(...eduBlock(e, d, iw)));
  main.push(heading("References", d, iw), para([run("Available on request.", d)]));
  return [new Table({
    width: { size: FULLW, type: WidthType.DXA }, columnWidths: [sw, mw], borders: noBorders(), layout: TableLayoutType.FIXED,
    rows: [new TableRow({ children: [
      new TableCell({ width: { size: sw, type: WidthType.DXA }, shading: { type: ShadingType.CLEAR, color: "auto", fill: d.side }, margins: pad, borders: noBorders(), children: side }),
      new TableCell({ width: { size: mw, type: WidthType.DXA }, margins: pad, borders: noBorders(), children: main }),
    ] })],
  })];
}
function letterHead(d) {
  if (d.sidebar) {
    return [para([run(P.name, d, { bold: true, size: 36, color: d.head })], { after: 20 }),
      para([run(`${P.town}  |  ${P.phone}  |  ${P.email}`, d, { size: 19, color: "444444" })], { after: 240, border: { bottom: { style: BorderStyle.SINGLE, size: 8, color: d.accent, space: 6 } } })];
  }
  return nameBlock(d, FULLW);
}
function coverLetter(d) {
  const c = [...letterHead(d)];
  const L = (t, o = {}) => para([run(t, d, o)], { after: 200 });
  c.push(para([run("19 December 2026", d)], { after: 200 }));
  ["Ms A. Patel", "Operations Manager", "Company Name Ltd", "Address line", "Town", "Postcode"].forEach((x, i, a) => c.push(para([run(x, d)], { after: i === a.length - 1 ? 200 : 0 })));
  c.push(L("Dear Ms Patel,"));
  c.push(para([run("Application for Operations Supervisor (ref. OPS-2041)", d, { bold: true })], { after: 200 }));
  c.push(L("I'm writing to apply for the Operations Supervisor role advertised on your website. I have six years' experience in " +
    "operations and customer service, and I currently plan rotas and supplier orders for a 42-person logistics site in Manchester."));
  c.push(L("In my current role I cut last-minute agency cover by a third by planning rotas further ahead and keeping a shared " +
    "holiday tracker. I also handle around £30,000 a month of supplier orders, so I'm used to checking details and chasing problems " +
    "before they reach customers. Before that, I led a customer service team of six and trained 15 new starters."));
  c.push(L("Your advert mentions improving delivery reporting. I built the missed-deliveries tracker my site now uses in its weekly " +
    "meetings, and I'd welcome the chance to do the same for your team."));
  c.push(L("My CV is attached. I'm available for interview at any time and can start after a four-week notice period. Thank you for your time."));
  c.push(para([run("Yours sincerely,", d)], { after: 600 }));
  c.push(para([run(P.name, d, { bold: true })]));
  return c;
}
function references(d) {
  const c = [...letterHead(d)];
  c.push(heading("References", d, FULLW));
  REFS.forEach((r) => {
    c.push(para([run(r[0], d, { bold: true })], { before: 160, after: 0, keepNext: true }));
    c.push(para([run(r[1], d, { italics: true, color: "444444" })], { after: 0, keepNext: true }));
    [r[2], `Phone: ${r[3]}`, `Email: ${r[4]}`, `Relationship: ${r[5]}`].forEach((x, i) => c.push(para([run(x, d)], { after: i === 3 ? 120 : 0, keepNext: i < 3 })));
  });
  c.push(para([run("Ask each referee before you give their details, and tell them about the job you've applied for.", d, { italics: true, size: 18, color: "777777" })], { before: 240 }));
  return c;
}
function doc(children, d, footer = true) {
  const foot = footer ? { default: new Footer({ children: [new Paragraph({ alignment: AlignmentType.RIGHT, children: [
    new TextRun({ text: P.name + "  ·  page ", font: d.font, size: 16, color: "999999" }),
    new TextRun({ children: [PageNumber.CURRENT], font: d.font, size: 16, color: "999999" })] })] }) } : undefined;
  return new Document({
    creator: "", title: "",
    styles: { default: { document: { run: { font: d.font, size: SZ, language: { value: "en-GB" } } },
      heading2: { run: { font: d.font, size: 22, bold: true, color: d.head }, paragraph: { spacing: { before: 200, after: 80 }, keepNext: true } } } },
    numbering: { config: [{ reference: "dots", levels: [{ level: 0, format: LevelFormat.BULLET, text: "•", alignment: AlignmentType.LEFT,
      style: { paragraph: { indent: { left: 300, hanging: 220 } }, run: { color: d.accent } } }] }] },
    sections: [{ properties: { page: { size: A4, margin: { top: M, bottom: M, left: M, right: M, footer: 400 } } }, footers: foot, children }],
  });
}
function guide() {
  const d = { font: "Arial", head: "1F3864", accent: "1F3864", upper: false, rule: true };
  const c = [];
  const H = (t) => heading(t, d, FULLW);
  const T = (t) => para([run(t, d)], { after: 100 });
  c.push(para([run("Your UK CV templates: quick guide", d, { bold: true, size: 36, color: d.head })], { after: 120 }));
  c.push(T("This pack has 3 designs (Classic, Modern and Minimal). Each design has a CV, a cover letter and a references page, " +
    "as editable Word files (A4). The person in them, Sam Taylor, is made up: replace every detail with your own."));
  c.push(H("How to edit"));
  ["Microsoft Word: open the file and click into any text to type over it. Delete a bullet point with Backspace; press Enter at the end of one to add another.",
    "Google Docs: upload the file to Google Drive, then right-click it > Open with > Google Docs. Check the layout after opening: fonts can change slightly.",
    "Apple Pages: File > Open. Check the layout, as above.",
    "To add a job: copy a whole job (title line, company line and bullets) and paste it above or below.",
    "Save as PDF before you send it (Word: File > Save As > PDF), unless the employer asks for a Word file.",
  ].forEach((x) => c.push(bullet(x, d)));
  c.push(H("Which design?"));
  ["Classic and Minimal are one column, which is easiest for the software some employers use to read CVs (applicant tracking systems).",
    "Modern has a side column. It looks good printed or emailed to a person, but some tracking systems read side columns less well: use Classic or Minimal for big online application portals.",
  ].forEach((x) => c.push(bullet(x, d)));
  c.push(H("Common UK CV conventions"));
  ["Keep it to 2 pages of A4 if you can (1 page is fine early in your career).",
    "Most UK CVs leave out a photo, date of birth, marital status and nationality. Employers don't need them to shortlist you.",
    "Put your most recent job first. Use dates as month and year.",
    "Write about what you achieved, with numbers where you can (\"trained 15 new starters\").",
    "Change your profile and cover letter for each job, so they match what the advert asks for.",
    "Many UK careers advisers suggest leaving out \"References available on request\" to save space: employers assume it. Delete that section if you need the room, and ask your referees before you give their details.",
    "Check the spelling and use UK spelling (organised, colour).",
  ].forEach((x) => c.push(bullet(x, d)));
  c.push(H("Words that help (start bullet points with them)"));
  c.push(T("Achieved · Arranged · Built · Cut · Delivered · Handled · Improved · Introduced · Led · Managed · Organised · Planned · " +
    "Reduced · Resolved · Set up · Supported · Trained · Won. Then add a number: how many, how much, how often, or how fast."));
  c.push(H("Good to know"));
  c.push(T("These are templates to help you lay out your own CV. They don't guarantee an interview or a job. " +
    "For free careers advice in England, see the National Careers Service (nationalcareers.service.gov.uk); " +
    "in Scotland, My World of Work; in Wales, Careers Wales; in Northern Ireland, nidirect Careers."));
  c.push(para([run("Made with the help of AI. Fonts used: Arial, Calibri and Georgia, which come with Word.", d, { italics: true, size: 18, color: "777777" })], { before: 200 }));
  return doc(c, d, false);
}

(async () => {
  const files = [];
  for (const [name, d] of Object.entries(DESIGNS)) {
    const jobs = [[`CV-${name}.docx`, d.sidebar ? cvSidebar(d) : cvSingle(d)], [`Cover-Letter-${name}.docx`, coverLetter(d)], [`References-${name}.docx`, references(d)]];
    for (const [fn, ch] of jobs) {
      fs.writeFileSync(path.join(OUT, fn), await Packer.toBuffer(doc(ch, d)));
      files.push(fn);
    }
  }
  fs.writeFileSync(path.join(OUT, "Quick-Guide.docx"), await Packer.toBuffer(guide()));
  files.push("Quick-Guide.docx");
  console.log("made", files.length, "files:", files.join(", "));
})();
