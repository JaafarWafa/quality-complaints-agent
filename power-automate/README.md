# Power Automate for desktop flow

The flow asks for a complaint, sends it to the API, adds a row to an Excel file and shows an alert when the complaint is urgent.

## Use it

1. Start the API (see the main README).
2. Create `complaints.xlsx` with these headers in row 1: Date, Complaint, Part, Lot, Defect, Severity, Next step.
3. In Power Automate for desktop, create an empty flow, copy all the text of `flow.txt` and paste it into the main area.
4. In the "Launch Excel" step, choose your own `complaints.xlsx`.
5. Close the Excel file and run the flow.
