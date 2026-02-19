// Google Apps Script Code
// 1. Go to extensions > Apps Script in your Google Sheet
// 2. Paste this code
// 3. Deploy as Web App (Execute as: Me, Who has access: Anyone)

const SHEET_NAME = 'Appointments';

function doPost(e) {
  const lock = LockService.getScriptLock();
  lock.tryLock(10000);

  try {
    const doc = SpreadsheetApp.getActiveSpreadsheet();
    let sheet = doc.getSheetByName(SHEET_NAME);
    
    if (!sheet) {
      sheet = doc.insertSheet(SHEET_NAME);
      sheet.appendRow(['Timestamp', 'Name', 'Date', 'Time', 'Reason', 'Status']);
    }

    const data = JSON.parse(e.postData.contents);
    const action = data.action;

    if (action === 'check_availability') {
      return checkAvailability(sheet, data);
    } else if (action === 'book_appointment') {
      return bookAppointment(sheet, data);
    } else {
      return ContentService.createTextOutput(JSON.stringify({ 'result': 'error', 'message': 'Invalid action' })).setMimeType(ContentService.MimeType.JSON);
    }

  } catch (e) {
    return ContentService.createTextOutput(JSON.stringify({ 'result': 'error', 'message': e.toString() })).setMimeType(ContentService.MimeType.JSON);
  } finally {
    lock.releaseLock();
  }
}

function checkAvailability(sheet, data) {
  const reqDate = data.date; // Format expected: YYYY-MM-DD
  const reqTime = data.time; // Format expected: HH:MM
  
  const headers = sheet.getRange(1, 1, 1, sheet.getLastColumn()).getValues()[0];
  const dateColIdx = headers.indexOf('Date');
  const timeColIdx = headers.indexOf('Time');
  const statusColIdx = headers.indexOf('Status');

  const rows = sheet.getDataRange().getValues();
  let isBooked = false;

  // Simple check: if a row exists with same date, time and status is 'Confirmed'
  for (let i = 1; i < rows.length; i++) {
    const row = rows[i];
    // Simple string comparison for simplicity in this demo. 
    // Ideally ensure dates are formatted consistently in the sheet.
    // We assume the sheet stores dates as strings or we convert them
    const sheetDate =  Utilities.formatDate(new Date(row[dateColIdx]), Session.getScriptTimeZone(), 'yyyy-MM-dd');
    const sheetTime = row[timeColIdx].toString(); 

    if (sheetDate === reqDate && sheetTime === reqTime && row[statusColIdx] === 'Confirmed') {
      isBooked = true;
      break;
    }
  }

  if (isBooked) {
    return ContentService.createTextOutput(JSON.stringify({ 'available': false, 'message': 'Slot is already booked.' })).setMimeType(ContentService.MimeType.JSON);
  } else {
    return ContentService.createTextOutput(JSON.stringify({ 'available': true, 'message': 'Slot is available.' })).setMimeType(ContentService.MimeType.JSON);
  }
}

function bookAppointment(sheet, data) {
  const name = data.name;
  const date = data.date;
  const time = data.time;
  const reason = data.reason;

  // Re-check availability strictly before booking to avoid race conditions (simplified here)
  
  sheet.appendRow([new Date(), name, date, time, reason, 'Confirmed']);
  
  return ContentService.createTextOutput(JSON.stringify({ 'result': 'success', 'message': 'Appointment booked successfully.' })).setMimeType(ContentService.MimeType.JSON);
}

// Helper for testing GET requests if needed, though we use POST for JSON
function doGet(e) {
  return ContentService.createTextOutput(JSON.stringify({ 'status': 'Teacher/Doctor Agent API is running' })).setMimeType(ContentService.MimeType.JSON);
}
