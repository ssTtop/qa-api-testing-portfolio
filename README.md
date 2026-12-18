# My QA Testing Work

What I tested as a **QA Tester Intern at Next Software (May 2026)**, how I tested it,
and how I write a test case.

[อ่านภาษาไทย](README.th.md)

> The system belongs to a client, so its name, readable screens, data and test results are not here.
> The examples are rewritten in general terms.

## The system

A web and mobile system where companies send in records of goods they receive and send out,
and officers check and approve them. Different people see different things, and data arrives
in several ways. I worked in a QA team and took part in every area below.

```mermaid
flowchart LR
    A[Log in] --> B[Company creates<br/>a record]
    B --> C{Officer checks}
    C -->|Send back| B
    C -->|Approve| D[Quantities<br/>recorded]
    D --> E[Reports and<br/>dashboard]
    E --> F[Sent to<br/>other systems]
```

## What I tested

| Area | Questions I had to answer |
|---|---|
| **Login and permissions** | Can only the right people get in? Does each role see only its own menus? What if someone opens a page address directly, or presses Back after logging out? |
| **Creating and approving records** | Can a record be created, sent, approved and sent back? Can it be approved twice by mistake? |
| **Data coming in** | Is the data the same when it is typed in, imported from Excel, sent through an API, or read from a database view? |
| **Calculations and reference tables** | Are the numbers right, with the right number of decimals? |
| **Reports** | Do search, filters, sorting and page numbers work, alone and combined? Do the Excel and PDF files match the screen? |
| **Dashboard** | Do the totals match the real records? |
| **Connections to other systems** | Does all the data arrive? What happens when the other system is slow or sends an error? |
| **Mobile app and different devices** | Does it work on phones, tablets and different browsers? |

## How I tested

1. **Understand the flow.** Who uses this page, what do they do first, and what should happen next?
2. **List the scenarios.** Normal use first, then mistakes people could make.
3. **Write the test cases.** Steps, test data and expected result, so anyone on the team can run them.
4. **Run them.** First on the dev environment, then on UAT, the version the client checks.
5. **Compare.** Is what happened the same as what should happen? Mark Pass or Fail and keep a screenshot.
6. **Report.** Write an issue with the steps to repeat it, tell the developer, and test again after the fix.

### Kinds of testing

| Kind | In plain words | Example |
|---|---|---|
| **Function / unit level** | Check one function on its own | Does this calculation give the right number? |
| **Functional** | Click through a feature like a user | Does the date filter show only those dates? |
| **API** | Skip the screen and send data straight to the system, with Postman | What comes back if a required value is missing? |
| **Integration** | Check that two parts agree | Is the number in the API the same as on the screen? |
| **End-to-end** | Follow one record through the whole system | Create → approve → record quantity → see it in the report |

For each feature I wrote **positive** cases (use it correctly) and **negative** cases
(use it wrongly and expect the system to refuse).

## How I write a test case

| Field | Example |
|---|---|
| **Test ID** | TC-IMPORT-02 |
| **Test case** | Importing a file that is not Excel is refused |
| **Pre-condition** | Logged in as a company user, on the import window |
| **Test steps** | 1. Click Import  2. Choose a PDF file  3. Click Confirm |
| **Test data** | `sample.pdf` |
| **Expected result** | 1. The file is refused  2. A message says only .xlsx is allowed  3. No record is created |
| **Actual result** | Filled in after running it |
| **Priority** | High |
| **Type** | Negative |
| **Result** | Pending → Pass or Fail |

[More examples: 8 test cases and an issue report →](docs/examples.md)

## Problems I learned to look for

- The system says "success", but the status did not change
- A filter works alone, but gives wrong results when combined with another
- A button is missing for a role that should have it
- A dropdown is empty, so the user cannot continue
- A number shows the wrong number of decimals
- The API and the screen show different values

## Tools

Google Sheets (test cases and issue log), Postman, Swagger, browser DevTools

---

**Also here:** [API practice](api-practice), a small project of my own on a public practice API.
