# Limiting Results in SQL

Limiting results in SQL is a common operation that allows you to restrict the number of rows returned by a query.

## Basic Syntax

The basic syntax for limiting results in SQL is as follows:

```sql
SELECT * FROM table_name LIMIT number_of_rows;
```

## Example

Let's say we have a table called `customers` with the following columns: `CustomerID`, `Name`, and `Country`. We want to retrieve only the first 5 customers.

```sql
SELECT * FROM customers LIMIT 5;
```

This query will return only the first 5 rows from the `customers` table.