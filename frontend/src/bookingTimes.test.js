import { describe, expect, it } from "vitest";
import { endTimes, formatDay, isWeekend, startTimes, todayText } from "./bookingTimes.js";

describe("bookingTimes", () => {
  it("offers starts from 08:00 to 17:30 and ends only after the chosen start, up to 18:00", () => {
    const starts = startTimes();
    expect(starts).toHaveLength(20);
    expect(starts[0]).toBe("08:00");
    expect(starts[starts.length - 1]).toBe("17:30");
    expect(starts).toContain("12:30");
    expect(endTimes("08:00")[0]).toBe("08:30");
    expect(endTimes("10:00")).toEqual(
      ["10:30", "11:00", "11:30", "12:00", "12:30", "13:00", "13:30", "14:00", "14:30"]
        .concat(["15:00", "15:30", "16:00", "16:30", "17:00", "17:30", "18:00"]),
    );
    expect(endTimes("17:30")).toEqual(["18:00"]);
  });

  it("knows weekends, writes the day like Mon 5 Jan and the local date without a zone", () => {
    expect(isWeekend("2099-01-03")).toBe(true);
    expect(isWeekend("2099-01-04")).toBe(true);
    expect(isWeekend("2099-01-05")).toBe(false);
    expect(formatDay("2099-01-05")).toBe("Mon 5 Jan");
    expect(todayText(new Date(2026, 11, 21, 23, 59))).toBe("2026-12-21");
  });
});
