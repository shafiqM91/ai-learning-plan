/**
 * Match report. Paste a match into the tab "new match" and the tab "report" builds itself.
 * It only touches those two tabs. It never sends or publishes anything.
 * The next line tells Google this script may only use this one spreadsheet.
 * @OnlyCurrentDoc
 */
const INPUT = 'new match';
const REPORT = 'report';
const NEEDED = ['minute', 'team', 'player', 'goal', 'xg', 'x', 'chart_y'];

// Runs when the sheet opens: makes the two tabs if they are missing.
function onOpen() {
  const book = SpreadsheetApp.getActiveSpreadsheet();
  [INPUT, REPORT].forEach(function (name) {
    if (!book.getSheetByName(name)) book.insertSheet(name, book.getSheets().length);
  });
}

// 1. TRIGGER. Runs by itself after any edit, but only acts on the "new match" tab.
function onEdit(e) {
  const input = e.range.getSheet();
  if (input.getName() !== INPUT) return;
  const book = SpreadsheetApp.getActiveSpreadsheet();
  const report = book.getSheetByName(REPORT) || book.insertSheet(REPORT, book.getSheets().length);
  if (e.range.getRow() === 1 && e.range.getColumn() === 1 && e.range.getNumRows() > 1) {
    clearOldMatch(input, e.range);
    splitCommas(input);
  }
  buildReport(input, report);
}

// A shorter match must not keep rows from the last one.
function clearOldMatch(input, pasted) {
  const lastRow = pasted.getNumRows(), lastCol = pasted.getNumColumns();
  const maxRow = input.getMaxRows(), maxCol = input.getMaxColumns();
  if (maxRow > lastRow) input.getRange(lastRow + 1, 1, maxRow - lastRow, maxCol).clearContent();
  if (maxCol > lastCol) input.getRange(1, lastCol + 1, maxRow, maxCol - lastCol).clearContent();
}

// Text copied from a CSV file lands in one column. This spreads it into columns.
function splitCommas(input) {
  const first = String(input.getRange(1, 1).getValue());
  if (first.indexOf(',') < 0) return;
  const lines = input.getRange(1, 1, input.getLastRow(), 1).getValues()
    .map(function (r) { return String(r[0]); }).filter(function (t) { return t.trim() !== ''; });
  const rows = Utilities.parseCsv(lines.join('\n'));
  const width = Math.max.apply(null, rows.map(function (r) { return r.length; }));
  const out = rows.map(function (r) {
    const row = r.map(function (v) { const t = v.trim(); return t !== '' && !isNaN(t) ? Number(t) : t; });
    while (row.length < width) row.push('');
    return row;
  });
  input.getRange(1, 1, input.getLastRow(), 1).clearContent();
  input.getRange(1, 1, out.length, width).setValues(out);
}

// 2. STEPS: read, check, then write the report or stop.
function buildReport(input, report) {
  report.getCharts().forEach(function (c) { report.removeChart(c); });
  report.getRange(1, 1, report.getMaxRows(), report.getMaxColumns()).clear().clearDataValidations();
  if (input.getLastRow() === 0) {
    report.getRange('A1').setValue('Waiting. Paste a match into cell A1 of the "new match" tab.');
    return;
  }
  const match = readMatch(input.getDataRange().getValues());
  if (match.problems.length) { stop(report, match.problems); return; }
  const problem = writeReport(report, match);
  if (problem) { report.clear(); stop(report, [problem]); return; }
  drawChart(report, match);
}

// 3. CHECK. Lists every problem. It never guesses a missing value.
function readMatch(values) {
  const heads = values[0].map(function (h) { return String(h).replace(/^\uFEFF/, '').trim().toLowerCase(); });
  const problems = [], col = {}, shots = [], seen = {};
  NEEDED.forEach(function (name) {
    col[name] = heads.indexOf(name);
    if (col[name] < 0) problems.push('Row 1 has no column called "' + name + '".');
  });
  if (problems.length) return { problems: problems };

  for (let i = 1; i < values.length; i++) {
    const row = values[i], n = i + 1;
    if (row.every(function (v) { return String(v).trim() === ''; })) continue;
    const get = function (name) { return typeof row[col[name]] === 'string' ? row[col[name]].trim() : row[col[name]]; };
    const number = function (name, low, high) {
      const v = get(name);
      if (v === '') problems.push('Row ' + n + ': ' + name + ' is empty.');
      else if (typeof v !== 'number' || v < low || v > high) {
        problems.push('Row ' + n + ': ' + name + ' is "' + v + '". It should be a number from ' + low + ' to ' + high + '.');
      }
      return v;
    };
    const shot = {
      minute: number('minute', 0, 130), team: get('team'), player: get('player'),
      goal: number('goal', 0, 1), xg: number('xg', 0, 1), x: number('x', 0, 120), y: number('chart_y', 0, 80)
    };
    if (shot.team === '') problems.push('Row ' + n + ': the team name is missing.');
    if (shot.player === '') problems.push('Row ' + n + ': the player name is missing.');
    if (typeof shot.goal === 'number' && shot.goal > 0 && shot.goal < 1) problems.push('Row ' + n + ': goal must be 0 or 1.');
    const key = JSON.stringify(row);
    if (seen[key]) problems.push('Row ' + n + ' is the same as row ' + seen[key] + '. Delete one if it is a copy.');
    seen[key] = seen[key] || n;
    shots.push(shot);
  }
  const teams = shots.map(function (s) { return s.team; }).filter(function (t, i, all) { return t !== '' && all.indexOf(t) === i; });
  if (!shots.length) problems.push('There are no shots under the headings.');
  else if (teams.length !== 2) problems.push('Found ' + teams.length + ' team names (' + teams.join(', ') + '). There should be 2. A spelling difference counts as another team.');
  return { problems: problems, shots: shots, teams: teams, col: col };
}

function stop(report, problems) {
  report.getRange('A1').setValue('STOPPED. No report was made.').setFontWeight('bold').setFontSize(14).setFontColor('#b3261e');
  report.getRange('A2').setValue('Fix these in the "new match" tab. The report builds itself when they are fixed.');
  report.getRange(4, 1, problems.length, 1).setValues(problems.map(function (p) { return [p]; }));
  SpreadsheetApp.getActiveSpreadsheet().toast(problems.length + ' to fix. See the report tab.', 'Match report stopped');
}

// 4. OUTPUT. A draft that waits for you to tick the box.
function writeReport(report, match) {
  const letter = function (name) { let n = match.col[name] + 1, s = ''; while (n > 0) { s = String.fromCharCode(65 + (n - 1) % 26) + s; n = Math.floor((n - 1) / 26); } return s; };
  const whole = function (name) { return "'" + INPUT + "'!$" + letter(name) + ':$' + letter(name); };
  const sum = match.teams.map(function (team) {
    const mine = match.shots.filter(function (s) { return s.team === team; });
    return { team: team, shots: mine.length, goals: mine.reduce(function (t, s) { return t + s.goal; }, 0), xg: mine.reduce(function (t, s) { return t + s.xg; }, 0) };
  });

  report.getRange('A5:E5').setValues([['Team', 'Shots', 'Goals', 'xG', 'xG per shot']]).setFontWeight('bold');
  sum.forEach(function (t, i) {
    const r = 6 + i;
    report.getRange(r, 1).setValue(t.team);
    report.getRange(r, 2).setFormula('=COUNTIF(' + whole('team') + ', A' + r + ')');
    report.getRange(r, 3).setFormula('=SUMIF(' + whole('team') + ', A' + r + ', ' + whole('goal') + ')');
    report.getRange(r, 4).setFormula('=SUMIF(' + whole('team') + ', A' + r + ', ' + whole('xg') + ')');
    report.getRange(r, 5).setFormula('=D' + r + '/B' + r);
  });
  report.getRange('D6:D7').setNumberFormat('0.00');
  report.getRange('E6:E7').setNumberFormat('0.000');

  // The sheet's formulas and this script count separately. They must agree.
  SpreadsheetApp.flush();
  const shown = report.getRange('B6:D7').getValues();
  const agree = sum.every(function (t, i) {
    return shown[i][0] === t.shots && shown[i][1] === t.goals && Math.abs(shown[i][2] - t.xg) < 0.0005;
  });
  if (!agree) return 'The formulas and the script counted different totals. Check the team names and numbers.';

  const line = function (t) { return t.team + ' ' + t.goals + ' (' + t.xg.toFixed(2) + ' xG)'; };
  report.getRange('A1').setValue(line(sum[0]) + ', ' + line(sum[1])).setFontWeight('bold').setFontSize(14);
  report.getRange('A2').setFormula('=IF(B3, "APPROVED by you", "DRAFT. Read it, then tick the box to approve")');
  report.getRange('A3').setValue('Approved?');
  report.getRange('B3').insertCheckboxes();

  report.getRange('A9').setValue('What the data says').setFontWeight('bold');
  report.getRange('A10:A12').setValues(findings(sum, match.shots).map(function (t) { return [t]; }));
  report.getRange('A14').setValue('Checks passed').setFontWeight('bold');
  report.getRange('A15:A17').setValues([
    [match.shots.length + ' shots read, none with missing or impossible values'],
    ['Two team names, no copied rows'],
    ['Totals counted twice, by formula and by script, and they agree']
  ]);
  report.setColumnWidth(1, 170);
  return '';
}

function findings(sum, shots) {
  const order = sum.slice().sort(function (a, b) { return b.xg - a.xg; });
  const top = order[0], low = order[1], f = function (n) { return n.toFixed(2); };
  const first = top.xg - low.xg < 0.1
    ? 'The chances were about even: ' + f(top.xg) + ' xG for ' + top.team + ' and ' + f(low.xg) + ' for ' + low.team + '.'
    : top.team + ' created the better chances: ' + f(top.xg) + ' xG from ' + top.shots + ' shots, against ' + f(low.xg) + ' from ' + low.shots + ' for ' + low.team + '.';
  const goals = shots.filter(function (s) { return s.goal === 1; }).sort(function (a, b) { return a.xg - b.xg; });
  const second = goals.length
    ? 'Least likely goal: ' + goals[0].player + ' (' + goals[0].team + '), minute ' + goals[0].minute + ', with an xG of ' + goals[0].xg.toFixed(3) + '.'
    : 'Nobody scored.';
  return [first, second, 'This data only covers shots. It cannot tell us who controlled the ball or defended well.'];
}

function drawChart(report, match) {
  const rows = [['x', match.teams[0], match.teams[1], 'Goal, ' + match.teams[0], 'Goal, ' + match.teams[1]]];
  match.shots.forEach(function (s) {
    const row = [s.x, '', '', '', ''];
    row[1 + match.teams.indexOf(s.team) + (s.goal === 1 ? 2 : 0)] = s.y;
    rows.push(row);
  });
  report.getRange(1, 12).setValue('Chart data, written by the script');
  const data = report.getRange(2, 12, rows.length, 5);
  data.setValues(rows);
  try {
    const chart = report.newChart().asScatterChart().addRange(data).setNumHeaders(1)
      .setTitle('Where the shots came from (goal on the right)')
      .setXAxisTitle('Distance up the pitch').setYAxisTitle('Across the pitch')
      .setXAxisRange(60, 120).setYAxisRange(0, 80)
      .setColors(['#2a78d6', '#c48a00', '#d62728', '#8c1a1a'])
      .setPosition(19, 1, 0, 0).build();
    report.insertChart(chart);
  } catch (err) {
    report.getRange('A18').setValue('The chart could not be drawn: ' + err.message);
  }
}
