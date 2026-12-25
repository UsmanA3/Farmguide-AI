# Backend contract

Every backend function returns a dictionary with these fields:

| Field | Type | Meaning |
|---|---|---|
| `status` | text | What happened (see below) |
| `answer` | text | The message to show the user |
| `warning` | text or `None` | Safety note. Show only when present |
| `source` | text or `None` | Where the facts came from. Show only when present |

Status values:

- `ok`: an answer was found
- `invalid_input`: something required is missing
- `no_result`: the guide has no reliable information
- `refused`: the request is unsafe
- `error`: something failed

Run the tests with `pytest` from the main folder.