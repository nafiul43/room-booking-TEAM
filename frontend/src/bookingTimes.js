// Time choices for the Book a room form (BR3.11). All times are local office time, as text.
const FIRST_MINUTE = 8 * 60;
const LAST_MINUTE = 18 * 60;
const STEP = 30;
const WEEKDAYS = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"];
const MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];

function clock(minutes) {
  const hours = String(Math.floor(minutes / 60)).padStart(2, "0");
  const rest = String(minutes % 60).padStart(2, "0");
  return `${hours}:${rest}`;
}

function minutesOf(text) {
  const [hours, rest] = text.split(":").map(Number);
  return hours * 60 + rest;
}

function range(from, to) {
  const times = [];
  for (let minute = from; minute <= to; minute += STEP) times.push(clock(minute));
  return times;
}

// 08:00 to 17:30 in half hours.
export function startTimes() {
  return range(FIRST_MINUTE, LAST_MINUTE - STEP);
}

// Only times after the chosen start, up to 18:00.
export function endTimes(start) {
  return range(minutesOf(start) + STEP, LAST_MINUTE);
}

function parts(dateText) {
  const [year, month, day] = dateText.split("-").map(Number);
  return { year, month, day, weekday: new Date(year, month - 1, day).getDay() };
}

export function isWeekend(dateText) {
  const { weekday } = parts(dateText);
  return weekday === 0 || weekday === 6;
}

// For example "Mon 5 Jan", the same wording the API uses.
export function formatDay(dateText) {
  const { month, day, weekday } = parts(dateText);
  return `${WEEKDAYS[weekday]} ${day} ${MONTHS[month - 1]}`;
}

// Today as YYYY-MM-DD in local time, with no time zone.
export function todayText(now = new Date()) {
  const month = String(now.getMonth() + 1).padStart(2, "0");
  const day = String(now.getDate()).padStart(2, "0");
  return `${now.getFullYear()}-${month}-${day}`;
}
