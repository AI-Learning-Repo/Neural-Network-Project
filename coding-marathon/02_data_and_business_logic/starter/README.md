# Data Starter

The starter files help you create a SQLite database for your travel application.

## Files

| Folder | Contents |
|---|---|
| `data/` | Simulated flights, hotels, activities and exchange rates. |
| `database/` | Example table definitions (`schema_example.sql`) and a script to load the data. |

## Create the database

Design your database tables before running the seed script. Review `database/schema_example.sql` as an example and write or adapt the table definitions for your design.

The seed script reads `database/schema_example.sql` to create the tables. If this file is missing, create it before running the script. It must define the `flights`, `hotels`, `tours` and `exchange_rates` tables. For the supplied script, column names and their order must match the fields in the corresponding JSON files. If you choose a different structure, update the script to match your design.

Once your table definitions are ready, open a terminal in this directory and run:

```bash
python database/seed_database.py travel.db
```

This creates a SQLite database called `travel.db`.

The script will not overwrite an existing database.

SQLite is included in Python. You do not need to install it separately.

![Data workflow](../../img/phase02-data.svg)

## About the starter code

The starter code is not a complete solution.

Use it as a starting point to build your own travel search and calculation functions.

Install any missing Python libraries that your solution needs.

You may use an LLM to help you understand, extend and debug the code.

Make sure you understand and test your code.