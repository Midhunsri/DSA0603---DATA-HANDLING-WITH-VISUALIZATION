# SET 1 - QUESTION 4: TABLEAU DASHBOARD GUIDE
Dataset: EV_Charging_Sessions.csv

1. Open Tableau Public and connect to the CSV file.
2. Check that Session_Date is recognised as a Date and Energy_kWh is a Number.

WORKSHEET 1 - ENERGY HIGHLIGHT TABLE
- Drag Station_City to Rows.
- Drag Charger_Type to Columns.
- Drag Energy_kWh to Text and Color (use SUM).
- Choose the Highlight Table from Show Me.

WORKSHEET 2 - MONTHLY ENERGY LINE CHART
- Drag Session_Date to Columns and choose Month (continuous or discrete month as appropriate).
- Drag Energy_kWh to Rows and keep SUM.
- Set Marks to Line.
- Rename the sheet "Monthly Energy Delivered".

DASHBOARD
- Create a new Dashboard.
- Add the Energy Highlight Table and Monthly Energy Delivered sheets.
- Show filters for Charger_Type and Session_Date.
- From each filter menu, choose Apply to Worksheets -> All Using This Data Source.
- Arrange the two charts clearly and add a title: EV Charging Station Utilization.
- Save or publish the workbook to Tableau Public.

EXPECTED OBSERVATIONS
- Chennai has the highest average cost per kWh in this six-session sample.
- Fast charging durations are shorter than slow charging durations in this sample.
- The dashboard allows users to compare energy by city and charger type and explore monthly energy totals.

Note: The dataset has only six sample records, so observations should not be treated as general market conclusions.
