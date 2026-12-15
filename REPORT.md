# Report, lab 23

**Name: Sobar Danil**
**Group: PO 25-Z**

## Links

- My `alembic` PR: https://github.com/Danil-ai-sys/kilc-po25-z-backend-lab23-Danil-ai-sys/pull/1
- My `display-name` PR: https://github.com/Danil-ai-sys/kilc-po25-z-backend-lab23-Danil-ai-sys/pull/2

## Output

Paste what these two commands print:

```
alembic history

3f1a9c2b7d10 -> a84e5b6c9d21 (head), add display_name
<base> -> 3f1a9c2b7d10, create tables

alembic current

INFO  [alembic.runtime.migration] Context impl SQLiteImpl.
INFO  [alembic.runtime.migration] Will assume non-transactional DDL.
a84e5b6c9d21 (head)
```

## Check

Why did the first `alembic upgrade head` in part B fail, and what do the three steps change? Two or three sentences.

The first `alembic upgrade head` in part B failed because the `users` table already had rows, and the new `display_name` column is empty (NULL) by default, while the model requires NOT NULL. The database cannot satisfy both at once. The three steps fix this in order: first the column is added with empty values allowed, then `UPDATE users SET display_name = name` fills it in for the existing users, and only then the column is made NOT NULL.

What happens to your users when you run `alembic downgrade -1` after part B?

After `alembic downgrade -1` the users stay in the table: only the `display_name` column is dropped, and `id`, `name` and `password_hash` are not changed. The `display_name` values are lost, but after the next `alembic upgrade head` the column is added again and filled from `name`.