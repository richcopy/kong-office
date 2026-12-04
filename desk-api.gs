/**
 * 💻 콩이 데스크 — Google Apps Script 웹앱 (desk.html 전용 API)
 *
 * 하는 일
 *  - GET  : Tasks 탭을 읽어 JSON(또는 JSONP)으로 돌려줍니다.  → 데스크 페이지가 답장을 읽는 길
 *  - POST : 할 일을 Tasks 탭 맨 아래에 Status=pending 으로 한 줄 추가합니다. → 데스크 페이지가 일을 보내는 길
 *
 * 붙이는 법 (3분)
 *  1) https://script.new 를 엽니다. (근이님 구글 계정으로)
 *  2) 이 파일 내용을 전부 복사해 편집기에 붙여넣고 저장(Ctrl+S)합니다.
 *  3) 오른쪽 위 [배포] → [새 배포] → 유형 ⚙️ → [웹 앱]
 *  4) 설명: 콩이 데스크 / 다음 사용자 인증 정보로 실행: 나 / 액세스 권한: 모든 사용자
 *  5) [배포] → 권한 검토(허용) → 나오는 '웹 앱 URL'(https://script.google.com/macros/s/..../exec)을 복사
 *  6) 콩이 데스크 페이지 → ⚙️ 연결 설정 → URL 붙여넣고 [연결 테스트] → [저장]
 *
 * ※ 코드를 고치면 [배포] → [배포 관리] → 수정 → 새 버전으로 다시 배포해야 반영됩니다.
 */

var SHEET_ID = '19i3nfY_iojx02qK2ui_KhwwqfEZxexPLy6bn0w2Nc-w'; // Pickle Desk 작업함
var SHEET_NAME = 'Tasks';
var KEY = '';        // 비워 두면 키 없이 동작합니다. 원하면 아무 긴 문자열로 바꾸고 페이지 설정의 '키'에도 같이 넣으세요.
var MAX_ROWS = 80;   // 최근 몇 줄까지 돌려줄지

function doGet(e) {
  var p = (e && e.parameter) || {};
  if (KEY && p.key !== KEY) return out_({ ok: false, error: 'key' }, p.callback);
  if (p.action === 'ping') return out_({ ok: true, mode: 'live', pong: now_() }, p.callback);
  return out_({ ok: true, mode: 'live', updated: now_(), tasks: readTasks_() }, p.callback);
}

function doPost(e) {
  var p = (e && e.parameter) || {};
  if (KEY && p.key !== KEY) return out_({ ok: false, error: 'key' }, p.callback);
  var task = String(p.task || '').trim();
  if (!task) return out_({ ok: false, error: 'empty' }, p.callback);
  if (task.length > 4000) task = task.slice(0, 4000);
  sheet_().appendRow(['', task, 'pending', 'task', '', '', now_(), '']);
  return out_({ ok: true, added: task.length }, p.callback);
}

function sheet_() {
  var ss = SpreadsheetApp.openById(SHEET_ID);
  return ss.getSheetByName(SHEET_NAME) || ss.getSheets()[0];
}

function readTasks_() {
  var sh = sheet_();
  var last = sh.getLastRow();
  if (last < 2) return [];
  var from = Math.max(2, last - MAX_ROWS + 1);
  var values = sh.getRange(from, 1, last - from + 1, 8).getValues();
  var out = [];
  for (var i = values.length - 1; i >= 0; i--) {          // 최신 줄이 위로
    var r = values[i];
    var task = String(r[1] || '').trim();
    if (!task) continue;
    out.push({
      task: task,
      status: String(r[2] || '').trim().toLowerCase(),
      category: String(r[3] || '').trim(),
      reply: String(r[4] || '').trim(),
      createdAt: fmt_(r[6]),
      updatedAt: fmt_(r[7])
    });
  }
  return out;
}

function fmt_(v) {
  if (!v) return '';
  if (Object.prototype.toString.call(v) === '[object Date]') {
    return Utilities.formatDate(v, 'Asia/Seoul', 'yyyy-MM-dd HH:mm:ss');
  }
  return String(v).trim();
}

function now_() {
  return Utilities.formatDate(new Date(), 'Asia/Seoul', 'yyyy-MM-dd HH:mm:ss');
}

function out_(obj, callback) {
  var body = JSON.stringify(obj);
  if (callback) {
    // JSONP: 페이지가 <script> 로 읽을 때 (CORS 없이 동작)
    return ContentService.createTextOutput(callback + '(' + body + ');')
      .setMimeType(ContentService.MimeType.JAVASCRIPT);
  }
  return ContentService.createTextOutput(body).setMimeType(ContentService.MimeType.JSON);
}
