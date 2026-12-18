# Test Plan

## What is tested
| System | What it is |
|---|---|
| [Swag Labs](https://www.saucedemo.com/) | A practice online shop: log in, choose products, pay |
| [Restful Booker](https://restful-booker.herokuapp.com/apidoc/index.html) | A practice hotel booking API |

Both are public and made for testing practice, so some bugs may be there on purpose.

## What is checked
| Kind of test | Question it answers |
|---|---|
| Functional (website) | Does each button, form and page work? |
| End-to-end | Can a customer finish the whole purchase? |
| API | Does the system behind the screen accept good data and refuse bad data? |
| Unit | Does one small piece of code give the right answer? |

Not checked: speed under heavy use, security attacks, and real payments.

## How cases are chosen
- **Positive:** use the system correctly and expect it to work.
- **Negative:** use it wrongly (wrong password, empty field, negative price) and expect it to refuse.
- **Expected results come from what a user should get**, not from what the system does today.

## Priority
- **High:** customers cannot buy, or data is wrong or exposed.
- **Medium:** a feature works badly, but there is a way around it.
- **Low:** small or cosmetic.

## Finished when
Every case has been run, and every failure has a bug report with steps to repeat it.
