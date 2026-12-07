/**
 * Daily bookings by campaign (Google Ads script). Schedule: daily, 11am (account time zone).
 *
 * Emails two tables, yesterday and the day before:
 *   campaign | spend | Event 1 | Event 4 | Bookings* | cost per booking
 * Bookings* = Event 1 + Event 4, counted by Conversion Time from the upload sheet
 * ("Google Ads Offline Conversions Master Log"), matched to campaigns by click ID
 * via click_view. This is faster than Google's own columns: the upload script sends
 * Event 4 at 10:48am for the previous day and Google shows it ~3 hours later.
 *
 * Read-only: reads the sheet and account reports, changes nothing. Click IDs stay
 * inside Google; the email has totals by campaign only (HIPAA: aggregate data only).
 *
 * Setup: Google Ads > Tools > Bulk actions > Scripts > + New script, paste this,
 * set RECIPIENTS, Authorize, Preview (PREVIEW = true logs instead of emailing),
 * then set PREVIEW = false and schedule Daily at 11:00.
 */
var SHEET_URL = 'https://docs.google.com/spreadsheets/d/1kygWQHS5Zx-VmolPGWiguMNV1feuas3MyEY_jTYjWH0/edit';
var TABS = {'Event1': 'Event 1', 'Event4': 'Event 4'};   // tab -> conversion name
var RECIPIENTS = 'you@example.com';                     // comma-separated
var PREVIEW = true;                                      // true: log only, no email
var MAX_LOOKBACK_DAYS = 45;                              // how far back to look for the click
var MIN_SPEND_TO_SHOW = 25;                              // hide tiny campaigns with no bookings

function main() {
  var tz = AdsApp.currentAccount().getTimeZone();
  var today = new Date();
  var days = [dayStr(today, -1, tz), dayStr(today, -2, tz)];

  // 1. Bookings from the sheet for the two days (by Conversion Time; rows are in upload order).
  var ss = SpreadsheetApp.openByUrl(SHEET_URL);
  var bookings = [];                                     // {gclid, event, day}
  var seen = {};
  for (var tab in TABS) {
    var sh = ss.getSheetByName(tab);
    var vals = sh.getRange(2, 1, sh.getLastRow() - 1, 2).getValues();
    for (var i = 0; i < vals.length; i++) {
      var g = String(vals[i][0]).trim(), t = vals[i][1];
      if (!g || !t) continue;
      var d = (t instanceof Date) ? Utilities.formatDate(t, tz, 'yyyy-MM-dd') : String(t).substring(0, 10);
      if (days.indexOf(d) < 0) continue;
      var key = g + '|' + tab + '|' + String(t);
      if (seen[key]) continue;                            // same row uploaded twice
      seen[key] = true;
      bookings.push({gclid: g, event: TABS[tab], day: d});
    }
  }

  // 2. Click ID -> campaign, walking back day by day until every click is found.
  var want = {}, left = 0, camp = {};
  bookings.forEach(function (b) { if (!want[b.gclid]) { want[b.gclid] = true; left++; } });
  var started = Date.now(), searchedTo = days[0];
  for (var k = 0; k < MAX_LOOKBACK_DAYS && left > 0; k++) {
    if (Date.now() - started > 20 * 60 * 1000) break;    // stay inside the 30-minute limit
    var day = dayStr(today, -1 - k, tz);
    searchedTo = day;
    var it = AdsApp.search("SELECT click_view.gclid, campaign.name FROM click_view WHERE segments.date = '" + day + "'");
    while (it.hasNext()) {
      var r = it.next();
      var gc = r.clickView.gclid;
      if (want[gc] && !camp[gc]) { camp[gc] = r.campaign.name; left--; }
    }
  }

  // 3. Spend by campaign for each day, then the tables.
  var html = '<div style="font-family:Arial,sans-serif;font-size:13px">';
  var text = '', detail = '';
  days.forEach(function (d, idx) {
    var spend = {};
    var it = AdsApp.search("SELECT campaign.name, metrics.cost_micros FROM campaign WHERE segments.date = '" + d +
                           "' AND metrics.cost_micros > 0");
    while (it.hasNext()) { var r = it.next(); spend[r.campaign.name] = (spend[r.campaign.name] || 0) + Number(r.metrics.costMicros) / 1e6; }
    var rows = {};
    function row(n) { return rows[n] || (rows[n] = {name: n, spend: spend[n] || 0, e1: 0, e4: 0}); }
    Object.keys(spend).forEach(row);
    var unmatched = 0;
    bookings.forEach(function (b) {
      if (b.day !== d) return;
      var n = camp[b.gclid];
      if (!n) { unmatched++; n = '(click not found)'; }
      if (b.event === 'Event 1') row(n).e1++; else row(n).e4++;
    });
    var list = Object.keys(rows).map(function (n) { return rows[n]; })
      .filter(function (r) { return r.e1 + r.e4 > 0 || r.spend >= MIN_SPEND_TO_SHOW; })
      .sort(function (a, b) { return b.spend - a.spend; });
    var groups = {All: tot(list, function () { return true; }),
                  'Non-brand': tot(list, function (r) { return !isBrand(r.name); }),
                  Brand: tot(list, function (r) { return isBrand(r.name); })};
    var label = (idx === 0 ? 'Yesterday' : 'Day before') + ' (' + d + ')';
    html += '<h3>' + label + '</h3>' + table(list, groups);
    if (unmatched) html += '<p>' + unmatched + ' booking(s) not matched to a click (looked back to ' + searchedTo + ').</p>';
    text += label + ': ' + money(groups.All.spend) + ', ' + groups.All.bk + ' Bookings*, CPB ' + cpb(groups.All) + '\n';
    detail += '\n' + label + '\n' + pad('Campaign', 48) + lpad('Spend', 9) + lpad('E1', 4) + lpad('E4', 4) +
              lpad('Bk*', 5) + lpad('CPB', 8) + '\n';
    ['All', 'Non-brand', 'Brand'].forEach(function (g) { detail += line(g.toUpperCase(), groups[g]) + '\n'; });
    list.forEach(function (r) { detail += line(r.name, r) + '\n'; });
    if (unmatched) detail += unmatched + ' booking(s) not matched to a click\n';
  });
  html += '<p style="color:#666">Bookings* = Event 1 + Event 4 from the offline upload sheet, by booking time, ' +
          'matched to the clicked campaign (last click). Google\'s own columns can differ slightly ' +
          '(data-driven attribution, click date). Late-entered bookings can still be added to a day.</p></div>';

  if (PREVIEW) { Logger.log('PREVIEW (no email sent). The email has these tables:\n' + detail); return; }
  MailApp.sendEmail({to: RECIPIENTS, subject: 'Paid search bookings: ' + text.split('\n')[0], body: text + detail, htmlBody: html});
}

function pad(s, n) { s = String(s); return s.length >= n ? s.substring(0, n - 1) + ' ' : s + new Array(n - s.length + 1).join(' '); }
function lpad(s, n) { s = String(s); return s.length >= n ? s : new Array(n - s.length + 1).join(' ') + s; }
function line(name, r) { var b = r.e1 + r.e4; return pad(name, 48) + lpad(money(r.spend), 9) + lpad(r.e1, 4) + lpad(r.e4, 4) + lpad(b, 5) + lpad(cpb(r), 8); }
function isBrand(n) { return n.toUpperCase().indexOf('_BRD_') >= 0; }
function tot(list, f) {
  var t = {spend: 0, e1: 0, e4: 0, bk: 0};
  list.forEach(function (r) { if (f(r)) { t.spend += r.spend; t.e1 += r.e1; t.e4 += r.e4; } });
  t.bk = t.e1 + t.e4; return t;
}
function cpb(r) { var b = r.bk !== undefined ? r.bk : r.e1 + r.e4; return b && r.spend ? money(r.spend / b) : '-'; }
function money(x) { return '$' + Math.round(x).toString().replace(/\B(?=(\d{3})+(?!\d))/g, ','); }
function dayStr(base, offset, tz) { return Utilities.formatDate(new Date(base.getTime() + offset * 864e5), tz, 'yyyy-MM-dd'); }
function table(list, groups) {
  var th = 'style="text-align:right;padding:3px 8px;border-bottom:1px solid #ccc"';
  var td = 'style="text-align:right;padding:3px 8px"';
  var h = '<table style="border-collapse:collapse"><tr><th style="text-align:left;padding:3px 8px;border-bottom:1px solid #ccc">Campaign</th>' +
          '<th ' + th + '>Spend</th><th ' + th + '>Event 1</th><th ' + th + '>Event 4</th><th ' + th + '>Bookings*</th><th ' + th + '>CPB</th></tr>';
  ['All', 'Non-brand', 'Brand'].forEach(function (g) {
    var t = groups[g];
    h += '<tr style="font-weight:bold;background:#f3f3f3"><td style="padding:3px 8px">' + g + '</td><td ' + td + '>' + money(t.spend) +
         '</td><td ' + td + '>' + t.e1 + '</td><td ' + td + '>' + t.e4 + '</td><td ' + td + '>' + t.bk + '</td><td ' + td + '>' + cpb(t) + '</td></tr>';
  });
  list.forEach(function (r) {
    h += '<tr><td style="padding:3px 8px">' + r.name + '</td><td ' + td + '>' + money(r.spend) + '</td><td ' + td + '>' + r.e1 +
         '</td><td ' + td + '>' + r.e4 + '</td><td ' + td + '>' + (r.e1 + r.e4) + '</td><td ' + td + '>' + cpb(r) + '</td></tr>';
  });
  return h + '</table>';
}
