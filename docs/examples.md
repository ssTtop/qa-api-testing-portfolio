# Examples

These use the same format as my internship work, rewritten in general terms. They do not
describe the client's system, and real results are left out.

## Test cases

| Test ID | Kind | Test case | Pre-condition | Steps | Test data | Expected result | Priority | Type |
|---|---|---|---|---|---|---|---|---|
| TC-LOGIN-01 | Functional | Log in with the correct account | On the login page | 1. Type username and password 2. Click Login | Valid account | The home page opens with the menus for that role | High | Positive |
| TC-LOGIN-02 | Functional | A page cannot be opened after logging out | Logged in | 1. Copy the page address 2. Log out 3. Open the address again | Page address | Sent to the login page, and no data is shown | High | Negative |
| TC-RECORD-01 | Functional | A record that is already approved cannot be approved again | The record's status is "Approved" | 1. Open the record 2. Look for the Approve button | Approved record | The button is not available and the status does not change | Medium | Negative |
| TC-IMPORT-02 | Functional | Importing a file that is not Excel is refused | On the import window | 1. Click Import 2. Choose a PDF file 3. Click Confirm | `sample.pdf` | The file is refused, a message says only .xlsx is allowed, and no record is created | High | Negative |
| TC-REPORT-03 | Functional | Two filters work together | The report has records of several products and dates | 1. Choose a date range 2. Choose one product 3. Click Search | 1–7 May, Product A | Only Product A records from 1–7 May are shown | High | Positive |
| TC-CALC-01 | Function / unit | A total is calculated and rounded correctly | - | 1. Enter the quantity and the factor 2. Read the result | 1,000 × 0.9985 | 998.50 | High | Positive |
| TC-API-04 | API | A request without the reference code is refused | Valid access token | 1. Remove the reference code from the body 2. Send the request in Postman | JSON body without the code | Status 400, a message names the missing value, and nothing is saved | High | Negative |
| TC-E2E-01 | End-to-end | One record goes through the whole flow | A company account and an officer account | 1. Company creates a record 2. Officer approves it 3. Record the quantity 4. Open the report | One new record | The status is correct at each step, and the report shows the same quantity | Critical | Positive |

## Issue report

When a test fails, the report must let a developer repeat the problem without asking me.

| Field | Example |
|---|---|
| **Title** | Approving a record shows "success", but the status does not change |
| **Where** | Record page, officer role, UAT |
| **Steps** | 1. Log in as an officer 2. Open a record with status "Waiting" 3. Click Approve |
| **Expected** | "Success" is shown and the status changes to "Approved" |
| **Actual** | "Success" is shown, but the status is still "Waiting" |
| **Priority / severity** | High / High: officers think the work is done, but it is not |
| **Evidence** | Screenshot, and the API response from browser DevTools |
| **Status** | New → Fixing → Ready to retest → Closed |
